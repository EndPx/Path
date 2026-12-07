"""Solve a bounded minimum-cost, time-indexed scheduling instance."""

from collections import Counter, defaultdict
import json
import sys


SCHEMA = {
    "description": (
        "Use integer slots from zero and one currency unit. Each mode consumes its "
        "resources and budgets in every active slot, including across period boundaries. "
        "budget period is the number of slots per accounting period, measured from slot zero. "
        "Use limit per period. Each predecessor must finish plus its lag before the successor starts. "
        "Activities occupy [start, finish) and may finish at horizon. "
        "Cost is the fixed total for choosing a mode. Optional earliest/latest_finish limit the activity window. "
        "This solver covers the modeled constraints only. Recheck all project requirements on export."
    ),
    "example": {
        "horizon": 8,
        "capacities": {"skid": 1},
        "budgets": {"water": {"period": 4, "limit": 9}},
        "activities": [
            {"id": "A", "modes": [
                {"id": "standard", "duration": 2, "cost": 3, "resources": {"skid": 1}, "budgets": {"water": 3}}
            ]},
            {"id": "B", "predecessors": {"A": 1}, "modes": [
                {"id": "standard", "duration": 1, "cost": 2, "resources": {"skid": 1}, "budgets": {"water": 2}}
            ]},
        ],
    },
}


def integer(value, label, minimum=0, maximum=10**9):
  if type(value) is not int or not minimum <= value <= maximum:
    raise ValueError(f"{label} must be an integer in [{minimum}, {maximum}]")
  return value


def key(value):
  if not isinstance(value, str) or not value.strip() or len(value) > 80:
    raise ValueError("Expected a nonempty ID of at most 80 characters")
  return value


def quantities(data, known):
  if not isinstance(data, dict) or any(name not in known for name in data):
    raise ValueError("Mode usage must name resources or budgets declared in the instance")
  return {name: integer(value, name) for name, value in data.items()}


def solve(instance, seconds=30):
  import numpy as np
  from scipy.optimize import Bounds, LinearConstraint, milp
  from scipy.sparse import coo_matrix

  horizon = integer(instance["horizon"], "horizon", 1, 2000)
  capacities = {key(id): integer(v, id) for id, v in instance.get("capacities", {}).items()}
  budgets = {
      key(id): (integer(v["period"], "budget period", 1, horizon), integer(v["limit"], id))
      for id, v in instance.get("budgets", {}).items()
  }
  raw = instance["activities"]
  if not isinstance(raw, list) or not 1 <= len(raw) <= 200 or len(capacities) + len(budgets) > 40:
    raise ValueError("Use 1â€“200 activities and at most 40 resources and budgets")
  ids = [key(item["id"]) for item in raw]
  if len(set(ids)) != len(ids):
    raise ValueError("Activity IDs must be distinct")

  columns = []
  mode_usage = {}
  dependencies = {}
  choices = defaultdict(list)
  resource_rows = defaultdict(dict)
  budget_rows = defaultdict(dict)
  # Bound model creation as well as the optimization call.
  contributions = 0
  for item in raw:
    activity = item["id"]
    dependencies[activity] = item.get("predecessors", {})
    start_at = integer(item.get("earliest", 0), "earliest", 0, horizon)
    finish_by = integer(item.get("latest_finish", horizon), "latest_finish", start_at, horizon)
    modes = item["modes"]
    if not isinstance(modes, list) or not 1 <= len(modes) <= 20:
      raise ValueError("Use 1â€“20 modes per activity")
    for mode in modes:
      name = key(mode["id"])
      pair = (activity, name)
      if pair in mode_usage:
        raise ValueError(f"Duplicate mode {name} for {activity}")
      duration = integer(mode["duration"], "duration", 1, horizon)
      cost = integer(mode["cost"], "cost")
      resources = quantities(mode.get("resources", {}), capacities)
      totals = quantities(mode.get("budgets", {}), budgets)
      mode_usage[pair] = (resources, totals)
      if any(v > capacities[r] for r, v in resources.items()):
        continue
      for start in range(start_at, finish_by - duration + 1):
        finish = start + duration
        index = len(columns)
        contributions += duration * len(resources) + len(totals) * duration
        if index >= 75_000 or contributions > 1_000_000:
          raise ValueError("Schedule matrix too large. Use a shorter horizon or fewer operating modes")
        choices[activity].append(index)
        columns.append((activity, name, start, finish, cost))
        for resource, used in resources.items():
          for period in range(start, finish):
            resource_rows[resource, period][index] = used
        for resource, used in totals.items():
          width, _ = budgets[resource]
          for period in range(start // width, (finish - 1) // width + 1):
            slots = min(finish, (period + 1) * width) - max(start, period * width)
            budget_rows[resource, period][index] = used * slots

  for activity, predecessors in dependencies.items():
    if not isinstance(predecessors, dict) or any(p not in dependencies or p == activity for p in predecessors):
      raise ValueError(f"Invalid predecessors for {activity}")
    for lag in predecessors.values():
      integer(lag, "predecessor lag", 0, horizon)
  if missing := [activity for activity in ids if not choices[activity]]:
    return {"status": "infeasible", "reason": "No mode fits the time or resource limits", "activities": missing}

  lowers, uppers = [], []
  row_ids, col_ids, values = [], [], []

  def add(row, lower, upper):
    for col, value in row.items():
      row_ids.append(len(lowers))
      col_ids.append(col)
      values.append(value)
    lowers.append(lower)
    uppers.append(upper)

  for activity, indices in choices.items():
    add({i: 1 for i in indices}, 1, 1)
    for previous, lag in dependencies[activity].items():
      contributions += len(indices) + len(choices[previous])
      if contributions > 1_000_000:
        raise ValueError("Schedule matrix too large. Reduce the number of activity modes or slots")
      precedence = {i: columns[i][2] for i in indices}
      precedence.update({i: -columns[i][3] for i in choices[previous]})
      add(precedence, lag, np.inf)
  for (resource, _), use in resource_rows.items():
    add(use, -np.inf, capacities[resource])
  for (resource, _), use in budget_rows.items():
    add(use, -np.inf, budgets[resource][1])

  size = len(columns)
  matrix = coo_matrix((values, (row_ids, col_ids)), shape=(len(lowers), size)).tocsc()
  result = milp(
      [row[4] for row in columns],
      integrality=np.ones(size),
      bounds=Bounds(0, 1),
      constraints=LinearConstraint(matrix, lowers, uppers),
      options={"time_limit": seconds},
  )
  if result.status == 2:
    return {"status": "infeasible"}
  if result.status not in (0, 1) or result.x is None:
    return {"status": "time_limit" if result.status == 1 else "unavailable"}

  selected = {i for i, value in enumerate(result.x) if value > 0.5}
  schedule = {}
  for activity, mode, start, finish, cost in (columns[i] for i in sorted(selected)):
    schedule[activity] = {"activity": activity, "mode": mode, "start": start, "finish": finish, "cost": cost}
  if len(selected) != len(ids) or set(schedule) != set(ids):
    return {"status": "unavailable", "reason": "Solver returned no integral candidate"}
  # Check the reconstructed schedule from its intervals, separately from the sparse matrix.
  usage, consumption = Counter(), Counter()
  for activity, row in schedule.items():
    start, finish = row["start"], row["finish"]
    if any(start < schedule[p]["finish"] + lag for p, lag in dependencies[activity].items()):
      return {"status": "unavailable", "reason": "Reconstructed schedule violates precedence"}
    res, budget = mode_usage[activity, row["mode"]]
    for slot in range(start, finish):
      for name, amount in res.items():
        usage[name, slot] += amount
      for name, amount in budget.items():
        consumption[name, slot // budgets[name][0]] += amount
  if (any(amount > capacities[name] for (name, _), amount in usage.items())
      or any(amount > budgets[name][1] for (name, _), amount in consumption.items())):
    return {"status": "unavailable", "reason": "Reconstructed schedule violates a resource limit"}
  gap = result.get("mip_gap")
  return {
      "status": "optimal" if result.status == 0 else "feasible",
      "cost": sum(row["cost"] for row in schedule.values()),
      "gap": float(gap) if gap is not None and np.isfinite(gap) else None,
      "schedule": list(schedule.values()),
  }


if __name__ == "__main__":
  try:
    payload = json.load(sys.stdin)
    print(json.dumps(SCHEMA if payload.get("schema") else solve(payload["instance"]), allow_nan=False))
  except (ValueError, TypeError, AttributeError, KeyError) as exc:
    sys.exit(f"Invalid schedule input: {exc}")
