"""Verify a file destination explicitly named in the task instruction."""

from pathlib import PurePosixPath
import re
import shlex

import taskbridge


_VERB = r"\b(?:write|save|deliver|submit|export|produce|hand back)\s+"
_FILENAME = r"\x60?([\w./-]+\.(?:zip|docx|csv|xlsx|json|pdf|ifc|py|md|txt))\b(?=\x60|[\s,;:!?)]|\.(?![\w./-])|$)"
_FILE_DESTINATION = _FILENAME + r"(?!\x60?\s+(?:in(?:to)?|under|inside)\b)"
_DIRECT = re.compile(_VERB + r"(?:(?:the|a|an|first|complete|final|version|of|as|at|to)\s+)*" + _FILE_DESTINATION,
                     re.IGNORECASE)
_INDIRECT = re.compile(_VERB + r"[^\r\n.;]{1,72}?\b(?:to|as|at)\s+" + _FILE_DESTINATION, re.IGNORECASE)
_WORKSPACE = re.compile(r"\b(?:you are )?working in\s+\x60?(/[^\s\x60]+)", re.IGNORECASE)
_EXCLUDED = {".git", ".apps_data", "artifacts", "grader", "graders", "tests",
             "verifier", "reference_answers"}


def declared_output(instruction: str, workdir: str) -> str | None:
  """Resolve one unambiguous file path. Leave multi-file contracts to the checklist."""
  workspace = _WORKSPACE.search(instruction)
  base = PurePosixPath(workspace[1].rstrip(".,;:") if workspace else workdir)
  paths = set()
  for rule in (_DIRECT, _INDIRECT):
    for match in rule.finditer(instruction):
      path = PurePosixPath(match[1])
      if not path.is_absolute() and (not base.is_absolute() or base == PurePosixPath("/")):
        return None
      path = base / path
      if ".." in path.parts or _EXCLUDED.intersection(part.lower() for part in path.parts):
        return None
      paths.add(path.as_posix())
  return next(iter(paths)) if len(paths) == 1 else None


async def check_output(session: taskbridge.Session, path: str) -> str | None:
  """Return a repairable issue, or leave an unavailable check visible in the log."""
  target = shlex.quote(path)
  # One shell round trip. Status 1 is a confirmed missing or unusable deliverable.
  command = f"test ! -L {target} && test -f {target} && test -s {target}"
  try:
    result = await session.exec(command, timeout_sec=8)
  except taskbridge.TaskError:
    result = {}
  code = result.get("exit_code")
  if result.get("timed_out") or code not in (0, 1):
    await session.log(f"Output path check unavailable: {path}")
  elif code == 0:
    await session.log(f"Output path check passed: {path}")
  else:
    await session.log(f"Output path check failed: {path}")
    return f"The required file {path} is missing, empty, or not a regular file."
  return None
