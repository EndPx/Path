"""Synthetic checks for the solver verification tool."""

import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from verify_solver_example import compare


EXAMPLE = {
    "runner": "check_example.py",
    "sourceLocation": "Synthetic textbook section 2.3, two-spring verification case",
    "metrics": [
        {"key": "movement", "unit": "mm", "expected": "2", "tolerance": "0.001"},
        {"key": "left_reaction", "unit": "kN", "expected": "24", "tolerance": "0"},
        {"key": "right_reaction", "unit": "kN", "expected": "36", "tolerance": "0"},
    ],
}

RUNNER = """import json
from solver import solve

movement, left, right = solve(60, 12, 18)
print(json.dumps({
    "movement": {"value": movement, "unit": "mm"},
    "left_reaction": {"value": left, "unit": "kN"},
    "right_reaction": {"value": right, "unit": "kN"},
}))
"""


def example_execution(stiffness_scale):
  with TemporaryDirectory() as tmp:
    root = Path(tmp)
    (root / EXAMPLE["runner"]).write_text(RUNNER, encoding="utf-8")
    (root / "solver.py").write_text(
        "def solve(load, left, right):\n"
        f"    left, right = left * {stiffness_scale}, right * {stiffness_scale}\n"
        "    movement = load / (left + right)\n"
        "    return movement, left * movement, right * movement\n",
        encoding="utf-8",
    )
    run = subprocess.run(
        [sys.executable, "--", EXAMPLE["runner"]], cwd=root,
        capture_output=True, text=True, timeout=10,
    )
    return {"exit_code": run.returncode, "output": run.stdout + run.stderr}


class SolverExampleTests(unittest.TestCase):
  def test_matches_executed_solver_example(self):
    report = compare(dict(EXAMPLE, execution=example_execution(1)))
    self.assertEqual(report["status"], "pass")
    self.assertEqual(report["source"], EXAMPLE["sourceLocation"])
    self.assertEqual([v["status"] for v in report["metrics"]], ["pass", "pass", "pass"])

  def test_catches_wrong_stiffness_even_if_reactions_balance(self):
    report = compare(dict(EXAMPLE, execution=example_execution(1000)))
    self.assertEqual(report["status"], "fail")
    self.assertEqual(report["metrics"][0]["actual"], "0.002")
    self.assertEqual(report["metrics"][0]["expected"], "2")
    self.assertEqual([v["status"] for v in report["metrics"]], ["fail", "pass", "pass"])

  def test_valid_repair_passes_repeated_example(self):
    self.assertEqual(compare(dict(EXAMPLE, execution=example_execution(1000)))["status"], "fail")
    self.assertEqual(compare(dict(EXAMPLE, execution=example_execution(1)))["status"], "pass")

  def test_mismatched_units_fail_and_missing_metrics_are_unchecked(self):
    output = json.dumps({"movement": {"value": 2, "unit": "in"},
                         "left_reaction": {"value": "NaN", "unit": "kN"}})
    report = compare(dict(EXAMPLE, execution={"exit_code": 0, "output": output}))
    self.assertEqual(report["status"], "fail")
    self.assertEqual(report["metrics"][0]["reason"], "Unit mismatch")
    self.assertEqual([v["status"] for v in report["metrics"]], ["fail", "unchecked", "unchecked"])

  def test_missing_metric_prevents_a_pass(self):
    output = json.dumps({"movement": {"value": 2.001, "unit": "mm"},
                         "left_reaction": {"value": 24, "unit": "kN"}})
    report = compare(dict(EXAMPLE, execution={"exit_code": 0, "output": output}))
    self.assertEqual(report["status"], "unchecked")
    self.assertEqual([v["status"] for v in report["metrics"]], ["pass", "pass", "unchecked"])

  def test_unusable_runner_response_never_passes(self):
    for payload, text in (
        ({"timed_out": True}, "timed out"),
        ({"exit_code": 0, "truncated": True}, "truncated"),
        ({"exit_code": 1, "output": "solver failed"}, "solver failed"),
        ({"exit_code": 0, "output": "diagnostic text"}, "one JSON object"),
    ):
      with self.subTest(text=text):
        report = compare(dict(EXAMPLE, execution=payload))
        self.assertEqual(report["status"], "unchecked")
        self.assertIn(text, report["reason"])

  def test_duplicate_expected_metrics_and_negative_tolerance_are_unchecked(self):
    execution = example_execution(1)
    for metrics in ([EXAMPLE["metrics"][0]] * 2, [dict(EXAMPLE["metrics"][0], tolerance="-1")]):
      with self.subTest(metrics=metrics):
        report = compare(dict(EXAMPLE, metrics=metrics, execution=execution))
        self.assertEqual(report["status"], "unchecked")


if __name__ == "__main__":
  unittest.main()
