import unittest
from copy import deepcopy

from schedule_solver import SCHEMA, solve


class ScheduleSolverTests(unittest.TestCase):
  def test_choose_cheapest_mode_with_daily_volume_and_shared_skid(self):
    fixture = deepcopy(SCHEMA["example"])
    fixture["activities"][1]["modes"].insert(0, {
        "id": "cheap", "duration": 1, "cost": 1,
        "resources": {"skid": 1}, "budgets": {"water": 10},
    })
    fixture["activities"].append({
        "id": "C", "earliest": 3, "latest_finish": 5,
        "modes": [{"id": "standard", "duration": 2, "cost": 4,
                   "resources": {"skid": 1}, "budgets": {"water": 3}}],
    })
    result = solve(fixture)
    self.assertEqual(result["status"], "optimal")
    self.assertEqual(result["cost"], 9)
    schedule = {row["activity"]: row for row in result["schedule"]}
    self.assertEqual(schedule["C"]["start"], 3)
    self.assertEqual(schedule["B"]["mode"], "standard")
    self.assertGreaterEqual(schedule["B"]["start"], 5)

  def test_infeasible_when_required_activities_share_the_only_slot(self):
    fixture = {
        "horizon": 1,
        "capacities": {"skid": 1},
        "activities": [
            {"id": id, "modes": [{"id": "a", "duration": 1, "cost": 1,
                                 "resources": {"skid": 1}}]} for id in ("A", "B")
        ],
    }
    self.assertEqual(solve(fixture)["status"], "infeasible")

  def test_rejects_unknown_predecessors_and_resources(self):
    fixture = deepcopy(SCHEMA["example"])
    fixture["activities"][1]["predecessors"] = {"missing": 0}
    with self.assertRaisesRegex(ValueError, "predecessors"):
      solve(fixture)
    fixture["activities"][0]["modes"][0]["resources"] = {"missing": 1}
    with self.assertRaisesRegex(ValueError, "declared"):
      solve(fixture)


class PeriodBudgetTests(unittest.TestCase):
  def test_overdraw_counts_all_rows_in_a_period(self):
    import base64
    import verify_table

    def encode(text):
      return base64.b64encode(text.encode()).decode()

    payload = {
        "candidate": {"path": "water.csv"},
        "candidate_data": encode("day,volume\n1,4\n1,7\n2,5\n"),
        "source_data": encode("day,cap\n1,10\n2,10\n"),
        "rule": {"kind": "period_budget", "capacities": {"path": "limits.csv"},
                 "period": "day", "quantity": "volume", "limitPeriod": "day",
                 "limit": "cap", "unit": "gal"},
    }
    report = verify_table.check(payload)
    self.assertEqual(report["status"], "fail")
    self.assertEqual(report["findings"][0]["actual"], "11")
    self.assertEqual(report["findings"][0]["limit"], "10")
