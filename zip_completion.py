"""Check a declared ZIP deliverable at its checkpoint and before completion."""

import asyncio
from dataclasses import dataclass
import io
import json
from pathlib import PurePosixPath
import re
import zipfile
import zlib

import completion_check
import taskbridge


OUTPUT = re.compile(
    r"\b(?:hand back|submit|deliver|write|save|export|produce)\s+"
    r"(?:(?:the|a|an|first|complete|final|version|of|as|at|to)\s+)*"
    r"\x60?([\w./-]+\.zip)\b",
    re.IGNORECASE,
)
MEMBER = re.compile(r"[\w./-]+\.(?:csv|xlsx|json|md|pdf|docx|txt)\b", re.IGNORECASE)
CONTENTS = re.compile(
    r"(?<![\w./:\\-])([\w./-]+\.zip)[\x60*]*"
    r"(?:[ \t]*\([^()\r\n]*\))?\s+containing\b[ \t]*:?[ \t]*([^\r\n]*)"
    r"(?:\r?\n[ \t]*(?:files|members|entries)\b[^\r\n]*:)?",
    re.IGNORECASE,
)
LIST_ITEM = re.compile(r"^([ \t]*)(?:[-*+]|\d+[.)])[ \t]+[\x60*]*([\w./-]+)\b")
EXCLUDED = {".git", ".apps_data", "artifacts", "tests", "grader",
            "graders", "verifier", "reference_answers"}
MAX_UNPACKED_BYTES = 100 * 1024 * 1024

FILE_STATE = """
import json, os, stat, sys
path, excluded = sys.argv[1], set(json.loads(sys.argv[2]))
if excluded.intersection(os.path.realpath(path).lower().split('/')):
    print(json.dumps({"status": "unavailable"}))
else:
    try:
        st = os.lstat(path)
    except FileNotFoundError:
        print(json.dumps({"status": "missing"}))
    else:
        if not stat.S_ISREG(st.st_mode):
            print(json.dumps({"status": "invalid"}))
        else:
            print(json.dumps({"status": "ready", "signature": [st.st_size, st.st_mtime_ns, st.st_ctime_ns]}))
"""


@dataclass(frozen=True)
class ZipCheck:
  output: str
  workspace: str | None
  members: tuple[str, ...]
  root_report: bool
  checkpoint: int | None

  def path(self, workdir: str) -> str:
    return (PurePosixPath(self.workspace or workdir) / self.output).as_posix()

  def instruction(self) -> str:
    timing = (
        f"Save the first complete ZIP by the brief's first-{self.checkpoint}-steps checkpoint. "
        if self.checkpoint else ""
    )
    return (
        "\n\nZIP deliverable checkpoint:\n"
        f"{timing}Write the package to {self.output}, then keep improving that file in place. "
        "Before finishing, reopen it and check that the brief's required files are present."
    )


def for_instruction(instruction: str) -> ZipCheck | None:
  outputs = {PurePosixPath(m[1]).as_posix() for m in OUTPUT.finditer(instruction)}
  if len(outputs) != 1:
    return None
  [output] = outputs
  if ".." in PurePosixPath(output).parts or EXCLUDED.intersection(output.lower().split("/")):
    return None
  workspace_match = re.search(r"\bworking in\s+\x60?(/[^\s\x60]+)", instruction, re.IGNORECASE)
  workspace = workspace_match[1].rstrip("/") if workspace_match else None
  if workspace and (".." in PurePosixPath(workspace).parts or EXCLUDED.intersection(workspace.lower().split("/"))):
    return None
  deadline = re.search(r"\bwithin\s+(?:your\s+)?first\s+(?:~\s*|about\s+)?([1-9]\d*)\s+steps\b",
                       instruction, re.IGNORECASE)
  members = []
  root_report = False
  base = PurePosixPath(workspace or ".")
  for match in CONTENTS.finditer(instruction):
    if base / match[1] != base / output:
      continue
    clause = match[2]
    members.extend(MEMBER.findall(clause))
    root_report |= bool(re.search(r"\b(?:a|the)\s+report\s+at\s+the\s+zip\s+root\b", clause, re.IGNORECASE))
    list_indent = None
    for line in instruction[match.end():].splitlines():
      if not line.strip():
        continue
      item = LIST_ITEM.match(line)
      if item:
        indent = len(item[1].expandtabs(4))
        if list_indent is None:
          list_indent = indent
        if indent < list_indent:
          break
        if indent == list_indent and MEMBER.fullmatch(item[2]):
          members.append(item[2])
      elif not line.startswith((" ", "\t")) or line.lstrip().startswith(("\x60\x60\x60", "~~~")):
        break
  return ZipCheck(output, workspace, tuple(dict.fromkeys(members)), root_report,
                  int(deadline[1]) if deadline else None)


async def snapshot(session: taskbridge.Session, check: ZipCheck):
  return await completion_check.run_json(
      session, FILE_STATE, [check.path(session.workdir), json.dumps(sorted(EXCLUDED))], 8
  )


def check_contents(payload: bytes, check: ZipCheck) -> tuple[str, str]:
  try:
    with zipfile.ZipFile(io.BytesIO(payload)) as archive:
      files = [entry for entry in archive.infolist() if not entry.is_dir()]
      names = {entry.filename for entry in files}
      if not files:
        return "failed", "The ZIP contains no files."
      if len(names) != len(files):
        return "failed", "The ZIP contains duplicate member names."
      if any(PurePosixPath(n).is_absolute() or ".." in PurePosixPath(n).parts or "\\" in n for n in names):
        return "failed", "Use relative ZIP member paths inside the archive."
      missing = [name for name in check.members if name not in names]
      if check.root_report and not any(
          "/" not in entry.filename and entry.file_size > 0
          and PurePosixPath(entry.filename).suffix.lower() in {".md", ".pdf", ".docx", ".txt"}
          for entry in files
      ):
        missing.append("a report at the ZIP root")
      if missing:
        return "failed", "Missing required ZIP members: " + ", ".join(missing)
      empty = [entry.filename for entry in files if entry.filename in check.members and entry.file_size == 0]
      if empty:
        return "failed", "Empty required ZIP members: " + ", ".join(empty)
      if sum(entry.file_size for entry in files) > MAX_UNPACKED_BYTES:
        return "unavailable", "ZIP integrity check exceeds the 100 MiB uncompressed bound."
      broken = archive.testzip()
      if broken:
        return "failed", f"Corrupt ZIP member: {broken}."
  except (OSError, EOFError, RuntimeError, ValueError, zipfile.BadZipFile, zlib.error) as exc:
    return "failed", f"Cannot read the ZIP: {exc}"
  return "passed", f"Readable ZIP with {len(files)} files and all recognized required members."


async def review(session: taskbridge.Session, check: ZipCheck, before: dict | None, stage: str) -> str:
  path = check.path(session.workdir)
  after = await snapshot(session, check)
  if not isinstance(after, dict) or after.get("status") not in ("missing", "invalid", "ready"):
    status, detail = "unavailable", "Could not inspect the declared ZIP path."
  elif after["status"] == "missing":
    status, detail = "failed", "The declared ZIP deliverable is missing."
  elif after["status"] == "invalid":
    status, detail = "failed", "The declared ZIP must be a regular file."
  elif before == after:
    status, detail = "failed", "The declared ZIP is unchanged from the task's initial files."
  else:
    try:
      payload = await session.read_file(path)
      status, detail = await asyncio.to_thread(check_contents, payload, check)
    except taskbridge.TaskError as exc:
      status, detail = "unavailable", str(exc)

  await session.log(f"ZIP {stage}: {status}: {path}: {detail}"[:1300])
  return f"{path}: {detail}" if status == "failed" else ""
