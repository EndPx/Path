"""Run a bounded IFC check before an agent declares completion."""

import json
from pathlib import Path
import re
import shlex

import taskbridge


SCAN = """
import json, os, stat, sys
excluded = {'.git', '.apps_data', 'artifacts', 'tests', 'grader', 'graders',
            'verifier', 'reference_answers'}
paths = {}
for supplied in dict.fromkeys(sys.argv[1:]):
    root = os.path.abspath(supplied)
    if (root == '/' or os.path.realpath(root) != root or
        excluded.intersection(part.lower() for part in root.split('/'))):
        continue
    for folder, dirs, files in os.walk(root):
        depth = os.path.relpath(folder, root).count(os.sep)
        dirs[:] = [d for d in dirs if d.lower() not in excluded] if depth < 6 else []
        for name in files:
            if not name.lower().endswith('.ifc'):
                continue
            candidate = os.path.join(folder, name)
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


def for_instruction(instruction: str) -> list[dict] | None:
  """Identify IFC authoring briefs and any named routing classes in them."""
  if not re.search(
      r"\b(?:writes?|generates?|produces?|exports?|deliver(?:s|ed)?|submits?)\s+"
      r"(?:as\s+)?(?:(?:a|an|the|one|single|valid|final)\s+)*"
      r"(?:IFC4?\b|`?[\w./-]+\.ifc\b)",
      instruction,
      re.IGNORECASE,
  ):
    return None
  names = list(dict.fromkeys(re.findall(r"\bIfc[A-Z]\w*Segment\b", instruction)))
  if not names and re.search(r"\b(?:route|routing)\b", instruction, re.IGNORECASE):
    names = ["IfcFlowSegment"]
  return [{"ifcClass": name} for name in names[:12]]


async def run_json(session: taskbridge.Session, script: str, args: list[str], timeout: int):
  command = shlex.join(["python3", "-c", script, *args])
  try:
    result = await session.exec(command, timeout_sec=timeout)
    if result.get("exit_code") != 0 or result.get("timed_out") or result.get("truncated"):
      return None
    return json.loads(result.get("output", ""))
  except (taskbridge.TaskError, ValueError):
    return None


async def snapshot(session: taskbridge.Session):
  result = await run_json(session, SCAN, ["/app", "/filesystem", session.workdir], 8)
  return result if isinstance(result, dict) else None


async def review(session: taskbridge.Session, required: list[dict], before: dict) -> str:
  """Return concrete repair feedback for IFCs changed by the agent."""
  after = await snapshot(session)
  if after is None:
    await session.log("IFC completion check unavailable: inventory failed.")
    return ""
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
    report = await run_json(session, script, [path, json.dumps(required)], 30)
    if isinstance(report, dict) and report.get("status") in ("passed", "failed"):
      await session.log(f"IFC completion check: {path} {json.dumps(report)[:1300]}")
      if report["status"] == "failed":
        findings.append(f"{path}: {json.dumps(report)[:1300]}")
    else:
      await session.log(f"IFC completion check unavailable: {path}")
  if len(candidates) > 3:
    await session.log("IFC completion check inspected the first three changed IFC files.")
  return "\n".join(findings)
