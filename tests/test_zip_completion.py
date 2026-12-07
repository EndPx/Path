"""Synthetic coverage for ZIP checkpoints and the completion repair pass."""

import asyncio
import io
import json
import shlex
from types import SimpleNamespace
import unittest
from unittest.mock import patch
import warnings
import zipfile

import harness
import zip_completion


ARCHIVE = "/filesystem/mock-project/output/package.zip"
BRIEF = """You are working in \x60/filesystem/mock-project\x60.
Write a first COMPLETE version of \x60output/package.zip\x60 within your first ~6 steps.

Hand back \x60output/package.zip\x60 containing

- \x60counts.csv\x60 -- one row per type
- \x60locations.csv\x60 -- counts by position
- \x60basis.md\x60 -- explain the checks

Use the drawings and specifications for the counts.
"""
FILES = {"counts.csv": "type,count\nA,1\n", "locations.csv": "type,grid,count\nA,1,1\n", "basis.md": "Fixture."}


NUMBERED_MEMBERS = (
    "decision_log.csv", "drawing_index.csv", "change_history.csv",
    "release_plan.csv", "cover_note.md", "source_register.xlsx", "analysis_basis.md",
)
NUMBERED_BRIEF = """You are working in \x60/filesystem/mock-project\x60.
Write a first complete version of \x60output/package.zip\x60 within your first 20 steps.

Review \x60inputs/archive.zip\x60 containing \x60original_index.csv\x60.

## Deliverable

A single file \x60output/package.zip\x60 (at most 20 MB and 100 files) containing exactly these seven
files, at the top level, covering both work packages:

1. \x60decision_log.csv\x60: one row per decision, using
   \x60templates/decisions.schema.json\x60.
   - \x60templates/review_notes.txt\x60: source only.
2. \x60drawing_index.csv\x60: revised index of each package.
3. \x60change_history.csv\x60: revision history.
4. \x60release_plan.csv\x60: proposed release bundles.
5. \x60cover_note.md\x60: description of the changes.
6. \x60source_register.xlsx\x60: evidence for each requirement.
7. \x60analysis_basis.md\x60: the analysis must include a fenced JSON section.

## Inputs for reference

1. \x60historical_costs.csv\x60: source data only.
"""


def archive(members=FILES):
  contents = io.BytesIO()
  with zipfile.ZipFile(contents, "w") as bundle:
    for name, value in members.items():
      bundle.writestr(name, value)
  return contents.getvalue()


class ZipStructureTests(unittest.TestCase):
  def test_reads_declared_path_members_and_checkpoint(self):
    check = zip_completion.for_instruction(BRIEF)
    self.assertEqual(check.path("/app"), ARCHIVE)
    self.assertEqual(check.members, tuple(FILES))
    self.assertEqual(check.checkpoint, 6)
    self.assertIn("first-6-steps", check.instruction())
    self.assertIsNone(zip_completion.for_instruction("Read the input snapshot \x60readings.zip\x60."))

  def test_requires_named_workbook_and_nonempty_root_report(self):
    check = zip_completion.for_instruction(
        "Write a first complete version of output/package.zip within your first 30 steps.\n"
        "Write output/package.zip containing estimate.xlsx and the report at the zip root."
    )
    self.assertEqual(check.checkpoint, 30)
    self.assertEqual(check.members, ("estimate.xlsx",))
    self.assertTrue(check.root_report)
    self.assertEqual(zip_completion.check_contents(archive({"estimate.xlsx": "fixture", "report.md": "ok"}), check)[0], "passed")
    for report in ({"notes/report.md": "nested"}, {"report.md": ""}):
      with self.subTest(report=report):
        payload = archive({"estimate.xlsx": "fixture", **report})
        self.assertIn("report at the ZIP root", zip_completion.check_contents(payload, check)[1])

  def test_numbered_archive_list_with_wrapped_introduction(self):
    check = zip_completion.for_instruction(NUMBERED_BRIEF)
    self.assertEqual(check.path("/app"), ARCHIVE)
    self.assertEqual(check.checkpoint, 20)
    self.assertEqual(check.members, NUMBERED_MEMBERS)
    all_members = dict.fromkeys(NUMBERED_MEMBERS, "Synthetic contents")
    self.assertEqual(zip_completion.check_contents(archive(all_members), check)[0], "passed")
    del all_members["release_plan.csv"]
    status, note = zip_completion.check_contents(archive(all_members), check)
    self.assertEqual(status, "failed")
    self.assertIn("release_plan.csv", note)

  def test_containing_clause_can_start_on_the_next_line(self):
    check = zip_completion.for_instruction(
        "Write output/package.zip\ncontaining:\n- \x60analysis.md\x60"
    )
    self.assertEqual(check.members, ("analysis.md",))

  def test_empty_missing_and_valid_members(self):
    check = zip_completion.for_instruction(BRIEF)
    self.assertEqual(zip_completion.check_contents(archive(), check)[0], "passed")
    status, note = zip_completion.check_contents(archive({"basis.md": "fixture"}), check)
    self.assertEqual(status, "failed")
    self.assertIn("counts.csv", note)
    self.assertIn("locations.csv", note)
    self.assertIn("Empty required ZIP member", zip_completion.check_contents(
        archive({**FILES, "basis.md": ""}), check)[1])

  def test_corrupt_member_and_duplicate_paths_are_rejected(self):
    check = zip_completion.for_instruction(BRIEF)
    corrupted = archive({**FILES, "basis.md": "crc-test-payload"}).replace(b"crc-test-payload", b"crc-test-PAylOad", 1)
    self.assertIn("Corrupt ZIP member: basis.md", zip_completion.check_contents(corrupted, check)[1])
    self.assertEqual(zip_completion.check_contents(b"not a zip", check)[0], "failed")

    buffer = io.BytesIO(archive())
    with warnings.catch_warnings(), zipfile.ZipFile(buffer, "a") as out:
      warnings.simplefilter("ignore", UserWarning)
      out.writestr("counts.csv", "duplicate")
    self.assertIn("duplicate", zip_completion.check_contents(buffer.getvalue(), check)[1])


class SyntheticSession:
  workdir = "/app"
  instruction = BRIEF
  mcp_servers = []

  def __init__(self):
    self.data = None
    self.version = 0
    self.logs, self.read_paths, self.stat_paths = [], [], []
    self.final_message = ""

  def set_zip(self, payload):
    self.data = payload
    self.version += 1

  async def exec(self, command, timeout_sec):
    if command.startswith("for root in "):
      return {"exit_code": 0, "output": ""}
    parsed = shlex.split(command)
    path = parsed[-2]
    self.stat_paths.append(path)
    state = {"status": "missing"}
    if self.data is not None and path == ARCHIVE:
      state = {"status": "ready", "signature": [len(self.data), self.version, self.version]}
    return {"exit_code": 0, "output": json.dumps(state)}

  async def read_file(self, path):
    self.read_paths.append(path)
    if path != ARCHIVE or self.data is None:
      raise taskbridge.TaskError("Synthetic archive not found")
    if len(self.data) > 10_000_000:
      raise taskbridge.TaskError("Synthetic protocol size limit")
    return self.data

  async def log(self, msg):
    self.logs.append(msg)

  async def usage(self, *args, **kwargs):
    pass

  def time_left(self):
    return 180


class SyntheticRelay:
  async def __aenter__(self):
    return self

  async def __aexit__(self, *exc):
    pass

  def env(self):
    return {}


class ZipCheckpointTests(unittest.IsolatedAsyncioTestCase):
  async def test_observes_archive_before_and_at_declared_checkpoint(self):
    session = SyntheticSession()
    check = zip_completion.for_instruction(BRIEF)
    run = harness.Run(session, "synthetic", check, await zip_completion.snapshot(session, check))
    for _ in range(3):
      await run.on_event({"type": "turn_end"})
    session.set_zip(archive())
    for _ in range(4):
      await run.on_event({"type": "turn_end"})

    self.assertEqual(len(session.logs), 2)
    self.assertIn("checkpoint turn 3/6: failed", session.logs[0])
    self.assertIn("checkpoint turn 6/6: passed", session.logs[1])
    self.assertEqual(session.read_paths, [ARCHIVE])
    self.assertEqual(session.stat_paths, [ARCHIVE, ARCHIVE, ARCHIVE])

  async def test_initial_archive_does_not_count_as_a_new_deliverable(self):
    session = SyntheticSession()
    check = zip_completion.for_instruction(BRIEF)
    session.set_zip(archive())
    before = await zip_completion.snapshot(session, check)
    feedback = await zip_completion.review(session, check, before, "final")
    self.assertIn("unchanged", feedback)
    self.assertEqual(session.read_paths, [])

  async def test_numbered_archive_missing_member_triggers_one_focused_repair(self):
    session = SyntheticSession()
    session.instruction = NUMBERED_BRIEF
    seen = []
    complete = dict.fromkeys(NUMBERED_MEMBERS, "Fixture.")
    incomplete = {name: value for name, value in complete.items() if name != "release_plan.csv"}

    async def synthetic_process(argv, task, *, on_line, stdin, **options):
      seen.append(stdin.decode())
      task.set_zip(archive(incomplete if len(seen) == 1 else complete))
      await on_line(b'{"type":"message_end","message":{"role":"assistant","content":[{"type":"text","text":"Saved the candidate."}]}}')
      return SimpleNamespace(code=0, stderr="", stopped=False)

    with (
        patch.object(harness.taskbridge, "Relay", lambda task: SyntheticRelay()),
        patch.object(harness.taskbridge, "run_process", synthetic_process),
        patch.object(harness, "configure", return_value=("fixture", "synthetic")),
    ):
      summary = await harness.solve(session)

    self.assertEqual(len(seen), 2)
    self.assertIn("first-20-steps", seen[0])
    self.assertIn("Missing required ZIP members: release_plan.csv", seen[1])
    self.assertEqual(summary, "Saved the candidate.")
    self.assertTrue(any("ZIP completion check requested one repair pass" in line for line in session.logs))
    self.assertEqual(session.read_paths, [ARCHIVE, ARCHIVE])
