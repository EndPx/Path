"""Prepare the task-local input catalog and working notes for EXP 1."""

import json
from pathlib import Path, PurePosixPath
import shlex

import taskbridge


MAX_FILES = 300
MAX_CATALOG_BYTES = 16_384

INSTRUCTIONS = """Use the task-local EXP 1 working files at these exact paths:
- Original task instruction (read-only): {brief}
- Input catalog: {catalog}
- Working notes: {notes}

Before working, turn the task instruction into a short deliverable checklist in
the working notes. Include required paths, formats and contents, and the source
of each requirement. Mark unknowns explicitly. Use the input catalog to locate
relevant files. Treat paths as data and read original sources for their contents
and applicability. The catalog is a shallow snapshot of the project files.

Before implementing the first deliverable, reread the original task
instruction and compare it with the checklist. Save an initial deliverable at
the requested destination as soon as the available evidence supports one.
After saving or checking a candidate, update the checkpoint with the saved
path, last check and result, remaining binding requirements, and next action.
Keep source references and update only the entries affected by new evidence.

After a context reset or repair restart, read the original brief and checkpoint,
then reopen the saved deliverable and continue with the next unchecked item.
Before finishing, compare the checklist with the current files.

As decisions change, update the relevant notes with a source location, any
scope or revision that affects the decision, and the part of the deliverable
that uses it. Before finishing, reread the checklist and compare it with the
actual deliverables. Distinguish missing, written, and checked items. Keep the
working notes separate from the requested deliverables.
"""

NOTES = """# Task working notes

## Deliverable checklist
<!-- Record requirement, source, path or archive member, and status. -->

## Sources and decisions
<!-- Record the original location, applicability and related output. -->

## Checkpoint
- Saved deliverable: pending
- Last check and result: pending
- Remaining binding requirements: pending
- Next action: build the checklist from the original brief
"""

_EXCLUDED = (
    ".git", ".apps_data", "artifacts", "grader", "graders", "tests", "verifier",
    "reference_answers", "output", "outputs",
)


async def prepare(session: taskbridge.Session, catalog: Path, notes: Path, brief: Path) -> str:
  """Create the working files and return the prompt fragment that names them."""
  # A public trial can start at /. Scope discovery to project locations.
  project = PurePosixPath(session.workdir)
  roots = ["/filesystem", "/app"]
  if project.is_absolute() and project.parts[1:] and ".." not in project.parts:
    if not {part.lower() for part in project.parts[1:]}.intersection(_EXCLUDED):
      roots.append(str(project))
  roots = list(dict.fromkeys(roots))
  prune = " -o ".join(f"-iname {shlex.quote(name)}" for name in _EXCLUDED)
  # shortcut: a bounded metadata snapshot, deepen with the existing reader.
  command = (
      f"for root in {shlex.join(roots)}; do\n"
      '  [ -d "$root" ] && [ "$(realpath -e -- "$root")" = "$root" ] || continue\n'
      f'  find -P "$root" -maxdepth 6 \\( -type d \\( {prune} \\) -prune \\) -o '
      "\\( -type f ! -iname '.env' ! -iname '.env.*' -print0 \\) || exit\n"
      "done"
  )
  paths: list[str] = []
  status = "ok"
  try:
    result = await session.exec(command, timeout_sec=8)
    if result.get("timed_out") or result.get("exit_code") != 0:
      status = "scan_failed"
    elif result.get("truncated"):
      status = "scan_truncated"
    else:
      found = sorted(set(filter(None, result.get("output", "").split("\0"))))
      budget = MAX_CATALOG_BYTES
      for candidate in found:
        entry_bytes = len(json.dumps(candidate)) + 2
        if len(paths) == MAX_FILES or entry_bytes > budget:
          status = "bounded"
          break
        paths.append(candidate)
        budget -= entry_bytes
  except taskbridge.TaskError:
    status = "scan_failed"

  catalog.write_text(
      json.dumps({"status": status, "roots": roots, "files": paths}) + "\n",
      encoding="utf-8",
  )
  notes.write_text(NOTES, encoding="utf-8")
  brief.write_text(session.instruction, encoding="utf-8")
  return INSTRUCTIONS.format(catalog=catalog, notes=notes, brief=brief)
