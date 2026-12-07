"""Run a bounded IFC check before an agent declares completion."""

import asyncio
from dataclasses import dataclass
import json
from pathlib import Path, PurePosixPath
import re
import shlex
import sys
import tempfile

import taskbridge


SCAN = """
import json, os, stat, sys
excluded = {'.git', '.apps_data', 'artifacts', 'tests', 'grader', 'graders',
            'verifier', 'reference_answers'}
paths = {}
target = sys.argv[1]
for supplied in dict.fromkeys(sys.argv[2:]):
    root = os.path.abspath(supplied)
    if (root == '/' or os.path.realpath(root) != root or
        excluded.intersection(part.lower() for part in root.split('/'))):
        continue
    for folder, dirs, files in os.walk(root):
        depth = os.path.relpath(folder, root).count(os.sep)
        dirs[:] = [d for d in dirs if d.lower() not in excluded] if depth < 6 else []
        for name in files:
            candidate = os.path.join(folder, name)
            if target:
                matches = candidate == target if target.startswith("/") else candidate.endswith("/" + target)
                if not matches:
                    continue
            elif not name.lower().endswith('.ifc'):
                continue
            if os.path.islink(candidate):
                continue
            st = os.stat(candidate)
            if not stat.S_ISREG(st.st_mode):
                continue
            paths[candidate] = [st.st_size, st.st_mtime_ns, st.st_ctime_ns]
            if len(paths) > 64:
                raise ValueError('IFC inventory exceeds 64 files')
print(json.dumps(paths))
"""
CHECKER = Path(__file__).with_name("verify_ifc.py")
SITE_CHECKER = Path(__file__).with_name("verify_site_ifc.py")


@dataclass(frozen=True)
class IfcCheck:
  required: list[dict]
  site_output: str | None = None


def for_instruction(instruction: str) -> IfcCheck | None:
  """Select the site deliverable or the generic IFC class checks."""
  site_networks = bool(re.search(r"\bDCD_Networks\b", instruction, re.IGNORECASE))
  if site_networks:
    paths = {
        PurePosixPath(path).as_posix()
        for path in re.findall(
            r"\b(?:submit|deliver|write|save|export)\s+"
            r"(?:(?:the|final|as|to|at)\s+)*`?([\w./-]+\.ifc)\b",
            instruction,
            re.IGNORECASE,
        )
        if ".." not in PurePosixPath(path).parts
    }
    if len(paths) == 1:
      return IfcCheck([], paths.pop())
  if not re.search(
      r"\b(?:writes?|generates?|produces?|exports?|deliver(?:s|ed)?|submits?)\s+"
      r"(?:as\s+)?(?:(?:a|an|the|one|single|valid|final)\s+)*"
      r"(?:IFC4?\b|`?[\w./-]+\.ifc\b)",
      instruction,
      re.IGNORECASE,
  ):
    return None
  names = list(dict.fromkeys(re.findall(r"\bIfc[A-Z]\w*Segment\b", instruction)))
  if not names and not site_networks and re.search(r"\b(?:route|routing)\b", instruction, re.IGNORECASE):
    names = ["IfcFlowSegment"]
  return IfcCheck([{"ifcClass": name} for name in names[:12]])


async def run_json(session: taskbridge.Session, script: str, args: list[str], timeout: int):
  command = shlex.join(["python3", "-c", script, *args])
  try:
    result = await session.exec(command, timeout_sec=timeout)
    if result.get("exit_code") != 0 or result.get("timed_out") or result.get("truncated"):
      return None
    return json.loads(result.get("output", ""))
  except (taskbridge.TaskError, ValueError):
    return None


async def snapshot(session: taskbridge.Session, target: str = ""):
  result = await run_json(session, SCAN, [target, "/app", "/filesystem", session.workdir], 8)
  return result if isinstance(result, dict) else None


async def inspect_site(session: taskbridge.Session, path: str) -> dict:
  """Read the final IFC via the task protocol and check it in the serve bundle."""
  try:
    payload = await session.read_file(path)
    with tempfile.TemporaryDirectory(prefix="path-ifc-") as folder:
      candidate = Path(folder) / "deliverable.ifc"
      candidate.write_bytes(payload)
      process = await asyncio.create_subprocess_exec(
          sys.executable, str(SITE_CHECKER), str(candidate),
          stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.DEVNULL,
      )
      reading = asyncio.create_task(process.communicate())
      cancellation = asyncio.create_task(session.cancelled.wait())
      try:
        done, _ = await asyncio.wait(
            {reading, cancellation}, timeout=30, return_when=asyncio.FIRST_COMPLETED
        )
        if cancellation in done:
          raise taskbridge.Cancelled()
        if reading not in done:
          return {"status": "unavailable", "reason": "Site IFC check timed out."}
        stdout, _ = reading.result()
        if process.returncode:
          return {"status": "unavailable", "reason": f"Site IFC checker exited {process.returncode}."}
        return json.loads(stdout)
      finally:
        cancellation.cancel()
        if not reading.done():
          if process.returncode is None:
            try:
              process.kill()
            except ProcessLookupError:
              pass
          await reading
  except (OSError, taskbridge.TaskError, ValueError) as exc:
    return {"status": "unavailable", "reason": str(exc)[:500]}


async def review_site(session: taskbridge.Session, declared: str, before: dict, after: dict) -> str:
  candidates = [
      path for path in after
      if path == declared or (not declared.startswith("/") and path.endswith("/" + declared))
  ]
  if not candidates:
    return f"Expected IFC deliverable {declared} is missing. Save the final site model at the declared path."
  if len(candidates) != 1:
    await session.log(f"Site IFC check unavailable: multiple files match {declared}.")
    return ""

  [path] = candidates
  if after[path] == before.get(path):
    return f"Expected IFC deliverable {path} is unchanged. Save the updated site model before finishing."
  report = await inspect_site(session, path)
  await session.log(f"Site IFC check: {path} {json.dumps(report)[:1300]}")
  if report["status"] != "failed":
    return ""
  if "reason" in report:
    return f"{path}: {report['reason']}"
  conflicts = "\n".join(
      f"- Road {item['road']} overlaps building footprint {item['building']} "
      f"by {item['overlap_m2']:.6g} m2."
      for item in report["conflicts"]
  )
  return (
      f"{path}: {report['conflict_count']} road/footprint overlaps in DCD_Networks.\n"
      f"{conflicts}\nCorrect the conflicting road corridors and rewrite the final IFC."
  )


async def review(session: taskbridge.Session, check: IfcCheck, before: dict) -> str:
  """Return concrete repair feedback for IFCs changed by the agent."""
  after = await snapshot(session)
  if after is None:
    await session.log("IFC completion check unavailable: inventory failed.")
    return ""
  if check.site_output:
    return await review_site(session, check.site_output, before, after)
  candidates = sorted(path for path in after if after[path] != before.get(path))
  if not candidates:
    return "No new or updated IFC was found. Run the required generator and save its IFC output."
  output_files = [
      path for path in candidates
      if {"output", "outputs", "submission"}.intersection(path.lower().split("/"))
  ]
  candidates = output_files or candidates
  findings = []
  script = CHECKER.read_text(encoding="utf-8")
  for path in candidates[:3]:
    if after[path][0] > 25 * 1024 * 1024:
      await session.log(f"IFC completion check skipped oversized file: {path}")
      continue
    report = await run_json(session, script, [path, json.dumps(check.required)], 30)
    if isinstance(report, dict) and report.get("status") in ("passed", "failed"):
      await session.log(f"IFC completion check: {path} {json.dumps(report)[:1300]}")
      if report["status"] == "failed":
        findings.append(f"{path}: {json.dumps(report)[:1300]}")
    else:
      await session.log(f"IFC completion check unavailable: {path}")
  if len(candidates) > 3:
    await session.log("IFC completion check inspected the first three changed IFC files.")
  return "\n".join(findings)
