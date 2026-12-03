"""Check a submitted Python generator with a fresh IFC output path."""

from dataclasses import dataclass
import json
from pathlib import PurePosixPath
import re

import completion_check
import taskbridge


SCRIPT_PATH = re.compile(
    r"(?P<quote>[\x60\"'])(?P<quoted>[\w./ -]+\.py)(?P=quote)"
    r"|(?<![\w./:\\-])(?P<bare>[\w./-]+\.py)(?![\w/\\-]|\.[\w.])",
    re.IGNORECASE,
)
CLAUSE_BREAK = re.compile(r"(?<=[.!?;])\s+|\n")
DELIVERABLE = re.compile(
    r"\b(?:submit|deliver|provide|sav(?:e|ed)|write|create|name|deliverables?|"
    r"(?:expected|required|final) output)\b[^\n]{0,120}$",
    re.IGNORECASE,
)
REQUIRED_FILE = re.compile(
    r"^\s+(?:is|must be)\s+(?:the\s+)?(?:required\s+|final\s+)?(?:deliverable|submitted)\b",
    re.IGNORECASE,
)
OUTPUT_HEADING = re.compile(
    r"^(?:(?:expected|required|final)\s+)?(?:outputs?|deliverables?|submission)\s*:?$",
    re.IGNORECASE,
)
OPTIONAL_SCRIPT = re.compile(
    r"\b(?:do not|don't|never|may use|can use|optional|helper)\b", re.IGNORECASE,
)
IFC4 = r"\bIFC[ -]?4\b"
OUTPUT_WORD = re.compile(r"\b(?:writ\w*|export\w*|produc\w*|generates?|sav\w*|outputs?|destination)\b", re.IGNORECASE)
IFC_OUTPUT = re.compile(
    rf"(?:{OUTPUT_WORD.pattern}[^.!?;\n]{{0,80}}{IFC4}|{IFC4}[^.!?;\n]{{0,80}}{OUTPUT_WORD.pattern})",
    re.IGNORECASE,
)
FIRST_ARGUMENT = re.compile(
    r"\b(?:sys\.)?argv\s*\[\s*1\s*\]|\bfirst\s+(?:(?:positional|command[- ]line|CLI)\s+)*argument\b",
    re.IGNORECASE,
)
EXCLUDED = {".git", ".apps_data", "artifacts", "tests", "grader", "graders",
            "verifier", "reference_answers"}


RUN_GENERATOR = """
import contextlib, io, json, os, stat, subprocess, sys, tempfile
from pathlib import Path

script, cwd, seconds, classes, checker_source = sys.argv[1:]
with tempfile.TemporaryDirectory(prefix="path-generator-") as folder:
    output = Path(folder) / "generated.ifc"
    with tempfile.TemporaryFile() as errors:
        try:
            process = subprocess.run(
                [sys.executable, script, str(output)], cwd=cwd,
                stdout=subprocess.DEVNULL, stderr=errors, timeout=int(seconds),
            )
        except subprocess.TimeoutExpired:
            print(json.dumps({"status": "unavailable", "reason": "The generator exceeded the local check time budget."}))
            sys.exit(0)
        if process.returncode:
            size = errors.seek(0, os.SEEK_END)
            errors.seek(max(0, size - 1000))
            detail = errors.read(1000).decode(errors="replace").strip()
            print(json.dumps({"status": "failed", "reason": f"Generator exited {process.returncode}: {detail}"}))
            sys.exit(0)
    try:
        st = output.lstat()
    except FileNotFoundError:
        st = None
    if st is None or not stat.S_ISREG(st.st_mode) or st.st_size == 0:
        print(json.dumps({"status": "failed", "reason": "The script did not write a non-empty IFC file to its first argument."}))
    else:
        checker = {"__name__": "path_ifc_checker"}
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile(checker_source, "verify_ifc.py", "exec"), checker)
            report = checker["inspect"](str(output), json.loads(classes))
        if report.get("schema") and report["schema"] != "IFC4":
            report = {"status": "failed", "reason": f"The generator wrote {report['schema']} instead of IFC4."}
        print(json.dumps(report))
"""


@dataclass(frozen=True)
class ScriptCheck:
  output: str
  workspace: str | None
  required: list[dict]

  def target(self) -> str:
    return (PurePosixPath(self.workspace) / self.output).as_posix() if self.workspace else self.output

  def cwd(self, script: str) -> str:
    if self.workspace:
      return self.workspace
    path = PurePosixPath(script)
    declared = PurePosixPath(self.output)
    if declared.is_absolute():
      return (path.parent.parent if path.parent.name == "output" else path.parent).as_posix()
    return path.parents[len(declared.parts) - 1].as_posix()

  def instruction(self) -> str:
    return (
        f"\n\nRun the final `{self.output}` from the task project with a fresh IFC path as "
        "its first argument. Verify the IFC from that run before reporting completion."
    )


def script_mentions(text: str) -> list[tuple[re.Match, PurePosixPath]]:
  return [(match, PurePosixPath(match["quoted"] or match["bare"]))
          for match in SCRIPT_PATH.finditer(text)]


def declares_ifc_argument(context: str) -> bool:
  context = " ".join(context.split())
  return IFC_OUTPUT.search(context) is not None and any(
      FIRST_ARGUMENT.search(clause) and OUTPUT_WORD.search(clause)
      for clause in CLAUSE_BREAK.split(context)
  )


def declared_script(instruction: str) -> PurePosixPath | None:
  blocks = re.split(r"\n[ \t]*\n", instruction.strip())
  declarations: dict[PurePosixPath, list[str]] = {}
  previous_line = ""
  for index, block in enumerate(blocks):
    mentions = script_mentions(block)
    for offset, (match, path) in enumerate(mentions):
      preceding = block[:match.start()]
      prefix = CLAUSE_BREAK.split(preceding)[-1]
      heading = next(
          (line for line in reversed(preceding.split("\n")[:-1])
           if line.strip() and not line.lstrip().startswith(("- ", "* ", "+ "))),
          previous_line,
      )
      end = next(
          (other.start() for other, other_path in mentions[offset + 1:] if other_path != path),
          len(block),
      )
      following = block[match.end():end]
      listed = OUTPUT_HEADING.fullmatch(heading.strip(" #*\t")) and re.fullmatch(
          r"[\s*+-]*(?:(?:one\s+)?(?:self-contained\s+)?(?:Python\s+)?"
          r"(?:script|generator)\s*(?::|at|named)\s*)?",
          prefix, re.IGNORECASE,
      )
      if OPTIONAL_SCRIPT.search(prefix):
        continue
      if not (listed or DELIVERABLE.search(prefix) or REQUIRED_FILE.match(following)):
        continue
      if path.anchor == "//" or ".." in path.parts or EXCLUDED.intersection(part.lower() for part in path.parts):
        continue

      # Keep the CLI contract near the declared file, without borrowing it from another script.
      context = following if SCRIPT_PATH.search(prefix) else f"{prefix} {following}"
      if end == len(block) and index + 1 < len(blocks):
        next_block = blocks[index + 1].lstrip()
        if not next_block.startswith("#") and all(
            other_path == path for _, other_path in script_mentions(next_block)
        ):
          context += "\n" + next_block
      declarations.setdefault(path, []).append(context)
    previous_line = block.rstrip().split("\n")[-1].strip()

  if len(declarations) != 1:
    return None
  [(path, contexts)] = declarations.items()
  return path if any(map(declares_ifc_argument, contexts)) else None


def for_instruction(instruction: str) -> ScriptCheck | None:
  path = declared_script(instruction)
  if path is None:
    return None

  working_in = re.search(r"\bworking in\s+(?:\x60(/[^\x60\n]+)\x60|(/[^\s\x60]+))", instruction, re.IGNORECASE)
  workspace = PurePosixPath(working_in[1] or working_in[2].rstrip(".,;:")) if working_in else None
  if workspace and (".." in workspace.parts or EXCLUDED.intersection(part.lower() for part in workspace.parts)):
    return None

  names = list(dict.fromkeys(re.findall(r"\bIfc[A-Z]\w*Segment\b", instruction)))
  if not names and re.search(r"\b(?:route|routing)\b", instruction, re.IGNORECASE):
    names = ["IfcFlowSegment"]
  return ScriptCheck(path.as_posix(), workspace.as_posix() if workspace else None,
                     [{"ifcClass": name} for name in names[:12]])


async def snapshot(session: taskbridge.Session, check: ScriptCheck):
  return await completion_check.snapshot(session, check.target())


async def review(session: taskbridge.Session, check: ScriptCheck, before: dict | None) -> str:
  after = await snapshot(session, check)
  if after is None:
    await session.log("Python deliverable check unavailable: could not inspect the declared path.")
    return ""
  if not after:
    return f"Expected Python deliverable {check.output} is missing. Save the generator at the declared path."
  if len(after) != 1:
    await session.log(f"Python deliverable check unavailable: multiple files match {check.output}.")
    return ""

  [path] = after
  if before is not None and after[path] == before.get(path):
    return f"Expected Python deliverable {path} is unchanged. Save the completed generator before finishing."

  left = session.time_left()
  budget = 85 if left is None else min(85, int(left) - 5)
  if budget < 10:
    await session.log("Python deliverable check unavailable: insufficient task time remains.")
    return ""
  report = await completion_check.run_json(
      session, RUN_GENERATOR,
      [path, check.cwd(path), str(min(60, max(1, budget - 10))),
       json.dumps(check.required), completion_check.CHECKER.read_text(encoding="utf-8")],
      budget,
  )
  if not isinstance(report, dict):
    await session.log(f"Python deliverable check unavailable: {path} could not be verified within the check budget.")
    return ""
  await session.log(f"Python deliverable check: {path} {json.dumps(report)[:1300]}")
  if report.get("status") != "failed":
    return ""
  if "reason" in report:
    return f"{path}: {report['reason']}"
  return (
      f"{path}: the freshly generated IFC failed its checks. "
      f"{json.dumps(report)[:1300]}\n"
      "Repair the generator and rerun it with a fresh first-argument output path."
  )
