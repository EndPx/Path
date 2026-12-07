"""Synthetic Python generator tests for the EXP 3.1 completion hook."""

import json
from pathlib import Path
import shlex
import subprocess
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import ifcopenshell
import ifcopenshell.guid

import completion_check
import harness
import script_completion
from test_verify_site_ifc import fixture
from test_zip_completion import SyntheticRelay


BRIEF = """You are working in \x60/filesystem/mock-project\x60.
For routing, deliver one self-contained Python script at \x60output/generate.py\x60
that writes one IFC4 file to sys.argv[1] (default output/model.ifc).
The routing uses IfcDuctSegment entities.
"""
PATH = "/filesystem/mock-project/output/generate.py"


class GeneratorTests(unittest.TestCase):
  def check(self, source, geometry=None, seconds=10):
    with tempfile.TemporaryDirectory() as folder:
      root = Path(folder)
      out = root / "output"
      out.mkdir()
      script = out / "generate.py"
      script.write_text(source, encoding="utf-8")
      (out / "model.ifc").write_text("Stale default output.", encoding="utf-8")
      initial = root / "fixture.ifc"
      fixture(initial, [[0, 1], [8, 1]])
      if geometry is not None:
        model = ifcopenshell.open(str(initial))
        building = model.by_type("IfcBuilding")[0]
        representation = building.Representation
        if geometry:
          building.Representation = None
        model.create_entity(
            "IfcDuctSegment", GlobalId=ifcopenshell.guid.new(), Name="Synthetic duct",
            ObjectPlacement=building.ObjectPlacement,
            Representation=representation if geometry else None,
        )
        model.write(str(initial))

      run = subprocess.run(
          [sys.executable, "-c", script_completion.RUN_GENERATOR,
           str(script), str(root), str(seconds),
           json.dumps([{"ifcClass": "IfcDuctSegment"}]),
           completion_check.CHECKER.read_text(encoding="utf-8")],
          text=True, capture_output=True, timeout=40,
      )
      self.assertEqual(run.returncode, 0, run.stderr)
      return json.loads(run.stdout)

  def test_accepts_new_ifc_with_measurable_segment(self):
    result = self.check(
        "from pathlib import Path\nimport sys\n"
        "target = Path(sys.argv[1])\n"
        "assert target.is_absolute() and not target.exists()\n"
        "target.write_bytes(Path('fixture.ifc').read_bytes())\n",
        geometry=True,
    )
    self.assertEqual(result["status"], "passed", result)
    self.assertEqual(result["classes"][0]["measurable"], 1)

  def test_ignoring_output_argument_does_not_validate_the_stale_default(self):
    result = self.check("print('done')")
    self.assertEqual(result["status"], "failed")
    self.assertIn("first argument", result["reason"])

  def test_reports_script_error_and_timeout(self):
    result = self.check("raise RuntimeError('synthetic generator failure')")
    self.assertEqual(result["status"], "failed")
    self.assertIn("synthetic generator failure", result["reason"])
    result = self.check("import time; time.sleep(5)", seconds=1)
    self.assertEqual(result["status"], "unavailable")
    self.assertIn("time budget", result["reason"])

  def test_rejects_invalid_ifc_and_segments_without_geometry(self):
    invalid = self.check(
        "import sys\nfrom pathlib import Path\nPath(sys.argv[1]).write_text('not IFC')\n"
    )
    self.assertEqual(invalid["status"], "failed")
    self.assertIn("open IFC", invalid["reason"])
    for geometry, expected_count in ((None, 0), (False, 1)):
      with self.subTest(geometry=geometry):
        result = self.check(
            "import sys\nfrom pathlib import Path\nPath(sys.argv[1]).write_bytes(Path('fixture.ifc').read_bytes())\n",
            geometry=geometry,
        )
        self.assertEqual(result["status"], "failed")
        self.assertEqual(result["classes"][0]["count"], expected_count)
        self.assertEqual(result["classes"][0]["measurable"], 0)


class ScriptContractTests(unittest.TestCase):
  def test_uses_the_declared_script_and_project(self):
    check = script_completion.for_instruction(BRIEF)
    self.assertEqual(check.target(), PATH)
    self.assertEqual(check.cwd(PATH), "/filesystem/mock-project")
    self.assertEqual(check.required, [{"ifcClass": "IfcDuctSegment"}])

  def test_ignores_python_that_is_only_a_working_tool(self):
    self.assertIsNone(script_completion.for_instruction(
        "Deliver submission/model.ifc. You may use the Python script at tools/build.py as a helper."
    ))
    self.assertIsNone(script_completion.for_instruction(
        "Write one Python script at output/notes.py. The report is out.txt."
    ))

  def test_recognizes_alternate_deliverable_wording(self):
    examples = (
        ("Save your generator as submission/build_routes.py. It must export IFC4 "
         "to the path passed as its first positional argument.", "submission/build_routes.py"),
        ("## **Expected output**\n\n- Report: \x60out/design.md\x60\n"
         "- One self-contained Python script at \x60out/route-model.py\x60\n\n"
         "The program takes the output IFC 4 path as its first command-line argument.", "out/route-model.py"),
        ("\x60deliverables/Routing Model.py\x60 is the required deliverable. Write the IFC-4 model "
         "to \x60sys.argv[1]\x60.", "deliverables/Routing Model.py"),
        ("Use tools/build.py to inspect the input. Submit output/create.py. "
         "It receives the destination for the IFC4 export in its first CLI argument.", "output/create.py"),
        ("The final Python generator must be saved to out/build.py. "
         "Its first argument is where it writes the IFC4 model.", "out/build.py"),
        ("Submit out/build.py.\n\nRun \x60./out/build.py\x60 to write IFC4 "
         "to the path in \x60argv[1]\x60.", "out/build.py"),
    )
    for brief, expected in examples:
      with self.subTest(expected=expected):
        check = script_completion.for_instruction(brief)
        self.assertIsNotNone(check)
        self.assertEqual(check.target(), expected)

  def test_does_not_borrow_the_cli_contract_from_another_script(self):
    for brief in (
        "Submit output/report.py. The supplied tools/build.py writes IFC4 to sys.argv[1].",
        "The supplied tools/build.py writes IFC4 to sys.argv[1]. Submit output/report.py.",
        "Use tools/build.py that writes IFC4 to sys.argv[1], but submit output/report.py.",
        "You may use the Python script at tools/build.py that writes IFC4 to sys.argv[1].",
        "Do not submit tools/build.py. It writes IFC4 to sys.argv[1].",
        "Submit output/entry.py. It reads an IFC4 input from the first positional argument.",
        "Submit output/entry.py. It writes IFC4 to the file set by --output.",
        "Submit output/entry.py. The first argument names the input file. "
        "It writes IFC4 to the file set by --output.",
    ):
      with self.subTest(brief=brief):
        self.assertIsNone(script_completion.for_instruction(brief))

  def test_skips_ambiguous_or_unsafe_declared_paths(self):
    for brief in (
        "Submit output/one.py and output/two.py. Each writes IFC4 to sys.argv[1].",
        "Save the script as ../outside/run.py. It writes IFC4 to sys.argv[1].",
        "Submit the script at verifier/check.py. It writes IFC4 to sys.argv[1].",
        "Submit output/archive.py.bak. It writes IFC4 to sys.argv[1].",
    ):
      with self.subTest(brief=brief):
        self.assertIsNone(script_completion.for_instruction(brief))

  def test_preserves_spaces_in_the_declared_project_and_filename(self):
    check = script_completion.for_instruction(
        "You are working in \x60/filesystem/West Campus\x60.\n\n"
        "Save your generator as \x60deliverables/Build Model.py\x60. "
        "Write the IFC4 output to its first argument."
    )
    self.assertEqual(check.target(), "/filesystem/West Campus/deliverables/Build Model.py")
    self.assertEqual(check.cwd(check.target()), "/filesystem/West Campus")

  def test_uses_located_project_root_without_a_workspace_hint(self):
    check = script_completion.for_instruction(
        "Deliver one self-contained Python script at output/generate.py that "
        "writes an IFC4 file to sys.argv[1] for routing."
    )
    self.assertEqual(check.cwd("/filesystem/subtask/output/generate.py"), "/filesystem/subtask")
    self.assertEqual(check.required, [{"ifcClass": "IfcFlowSegment"}])


class ScriptCompletionTests(unittest.IsolatedAsyncioTestCase):
  instruction = BRIEF
  workdir = "/app"
  expected_path = PATH
  mcp_servers = []

  async def asyncSetUp(self):
    self.final_message = ""
    self.logs, self.executions = [], []
    self.file_signature = None
    self.valid_ifc = False

  def time_left(self):
    return 180

  async def log(self, msg):
    self.logs.append(msg)

  async def usage(self, *args, **kwargs):
    pass

  async def exec(self, command, timeout_sec):
    if command.startswith("for root in "):
      return {"exit_code": 0, "output": ""}
    args = shlex.split(command)
    body = args[2]
    self.assertGreater(timeout_sec, 0)
    if body == completion_check.SCAN:
      self.assertEqual(args[3], self.expected_path)
      data = {self.expected_path: self.file_signature} if self.file_signature is not None else {}
    else:
      self.assertEqual(body, script_completion.RUN_GENERATOR)
      self.assertEqual(args[3:5], [self.expected_path, "/filesystem/mock-project"])
      self.executions.append(args[3])
      data = {"status": "passed"} if self.valid_ifc else {
          "status": "failed", "classes": [{"ifcClass": "IfcDuctSegment", "count": 1, "measurable": 0}]
      }
    return {"exit_code": 0, "output": json.dumps(data)}

  async def test_unchanged_template_is_not_executed(self):
    self.file_signature = [10, 1, 1]
    check = script_completion.for_instruction(BRIEF)
    before = await script_completion.snapshot(self, check)
    findings = await script_completion.review(self, check, before)
    self.assertIn("unchanged", findings)
    self.assertEqual(self.executions, [])

  async def test_missing_script_is_actionable(self):
    check = script_completion.for_instruction(BRIEF)
    findings = await script_completion.review(self, check, {})
    self.assertIn("is missing", findings)
    self.assertEqual(self.executions, [])

  async def test_generated_ifc_failure_triggers_one_repair(self):
    self.instruction = (
        "You are working in \x60/filesystem/mock-project\x60.\n\n"
        "## Deliverables\n\n- \x60deliverables/build_routing.py\x60\n\n"
        "The generator writes the IFC4 output to its first positional argument. "
        "The routing uses IfcDuctSegment entities."
    )
    self.expected_path = "/filesystem/mock-project/deliverables/build_routing.py"
    prompts = []

    async def synthetic_pi(argv, session, *, on_line, stdin, **options):
      prompts.append(stdin.decode())
      session.file_signature = [20, len(prompts) + 1, 3]
      session.valid_ifc = len(prompts) == 2
      await on_line(b'{"type":"message_end","message":{"role":"assistant","content":[{"type":"text","text":"Generator saved."}]}}')
      return SimpleNamespace(code=0, stderr="", stopped=False)

    with (
        patch.object(harness.taskbridge, "Relay", lambda task: SyntheticRelay()),
        patch.object(harness.taskbridge, "run_process", synthetic_pi),
        patch.object(harness, "configure", return_value=("fixture", "synthetic")),
    ):
      response = await harness.solve(self)

    self.assertEqual(response, "Generator saved.")
    self.assertEqual(self.executions, [self.expected_path, self.expected_path])
    self.assertEqual(len(prompts), 2)
    self.assertIn("first argument", prompts[0])
    self.assertIn("freshly generated IFC failed", prompts[1])
    self.assertTrue(any('"status": "passed"' in line for line in self.logs))


  async def test_checks_saved_candidate_at_cutoff_and_skips_unusable_repair(self):
    for stopped in (False, True):
      with self.subTest(stopped=stopped):
        self.executions.clear()
        self.file_signature = None
        self.instruction = BRIEF

        async def synthetic_pi(argv, session, *, on_line, **options):
          session.file_signature = [20, 2, 3]
          await on_line(b'{"type":"message_end","message":{"role":"assistant","content":[{"type":"text","text":"Candidate saved."}]}}')
          return SimpleNamespace(code=0, stderr="", stopped=stopped)

        remaining = harness.STOP_BEFORE_SEC + (60 if stopped else 10)
        with (
            patch.object(self, "time_left", return_value=remaining),
            patch.object(harness.taskbridge, "Relay", lambda task: SyntheticRelay()),
            patch.object(harness.taskbridge, "run_process", synthetic_pi),
            patch.object(harness, "configure", return_value=("fixture", "synthetic")),
        ):
          response = await harness.solve(self)

        self.assertEqual(self.executions, [self.expected_path])
        self.assertIn("Candidate saved.", response)
        self.assertIn("check remains unresolved", response)


if __name__ == "__main__":
  unittest.main()
