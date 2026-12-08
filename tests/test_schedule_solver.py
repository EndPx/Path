import unittest
from collections import Counter
from copy import deepcopy

from schedule_solver import SCHEMA, solve


def frame_sized_fixture():
  activities, reservations = [], []
  for zone in range(42):
    ids = [f"zone-{zone}-{stage}" for stage in range(7)]
    for stage, name in enumerate(ids):
      resources = {"gang": 1}
      if stage in (0, 4):
        resources["crane"] = 2
      activities.append({
          "id": name, "predecessors": {ids[stage - 1]: 0} if stage else {},
          "modes": [{"id": "fixed", "duration": 1, "cost": 10, "resources": resources}],
      })
    reservations.append({
        "id": f"scaffold-{zone}", "start": {"activity": ids[0], "event": "finish"},
        "finish": {"activity": ids[-1], "event": "finish"},
        "resources": {"scaffold": 1},
    })
  return {
      "horizon": 90, "capacities": {"gang": 8, "crane": 6, "scaffold": 6},
      "activities": activities, "reservations": reservations,
  }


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
    fixture = deepcopy(SCHEMA["example"])
    fixture["activities"][0]["modes"][0]["resources"] = {"missing": 1}
    with self.assertRaisesRegex(ValueError, "declared"):
      solve(fixture)


  def test_frame_sized_schedule_uses_one_pool_across_all_zones(self):
    fixture = frame_sized_fixture()
    result = solve(fixture)
    self.assertIn(result["status"], {"optimal", "feasible"}, result)
    schedule = {row["activity"]: row for row in result["schedule"]}
    self.assertEqual(len(schedule), 294)
    self.assertEqual(len(result["reservations"]), 42)
    self.assertEqual(result["cost"], 2940)
    demand = Counter()
    for activity in fixture["activities"]:
      row = schedule[activity["id"]]
      self.assertEqual(row["finish"] - row["start"], 1)
      self.assertLessEqual(row["finish"], fixture["horizon"])
      for previous, lag in activity["predecessors"].items():
        self.assertGreaterEqual(row["start"], schedule[previous]["finish"] + lag)
      for resource, amount in activity["modes"][0]["resources"].items():
        demand[resource, row["start"]] += amount
    for source, hold in zip(fixture["reservations"], result["reservations"]):
      self.assertEqual(hold["start"], schedule[source["start"]["activity"]]["finish"])
      self.assertEqual(hold["finish"], schedule[source["finish"]["activity"]]["finish"])
      for day in range(hold["start"], hold["finish"]):
        demand["scaffold", day] += 1
    self.assertTrue(all(amount <= fixture["capacities"][name]
                        for (name, _), amount in demand.items()))

  def test_reservation_conflicts_with_use_during_idle_gap(self):
    def activity(name, start, resources):
      return {
          "id": name, "earliest": start, "latest_finish": start + 1,
          "modes": [{"id": "fixed", "duration": 1, "cost": 0, "resources": resources}],
      }

    fixture = {
        "horizon": 4, "capacities": {"scaffold": 1},
        "activities": [activity("install", 0, {}), activity("remove", 3, {}),
                       activity("other-zone", 2, {"scaffold": 1})],
        "reservations": [{
            "id": "held", "start": {"activity": "install", "event": "finish"},
            "finish": {"activity": "remove", "event": "finish", "offset": -1},
            "resources": {"scaffold": 1},
        }],
    }
    self.assertEqual(solve(fixture)["status"], "infeasible")
    fixture["reservations"].clear()
    self.assertEqual(solve(fixture)["status"], "optimal")

  def test_completion_cost_is_included_in_mode_choice(self):
    fixture = {
        "horizon": 6,
        "activities": [{
            "id": "A", "finish_cost_per_slot": 3,
            "modes": [{"id": "slow", "duration": 4, "cost": 0},
                      {"id": "fast", "duration": 2, "cost": 2}],
        }],
    }
    result = solve(fixture)
    self.assertEqual(result["status"], "optimal")
    self.assertEqual(result["cost"], 8)
    self.assertEqual(result["schedule"][0]["mode"], "fast")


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
