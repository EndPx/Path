"""Solve multi-mode project schedules with OR-Tools CP-SAT."""

from collections import Counter, defaultdict
import json
import sys


MAX_ACTIVITIES = 500
MAX_RESERVATIONS = 1000
MAX_BUDGET_TERMS = 50_000

SCHEMA = {
    "description": (
        f"Use integer slots from zero, at most {MAX_ACTIVITIES} activities, "
        "and consistent integer units for demand, capacity, and costs. "
        "Each activity chooses one mode with a fixed duration and cost. "
        "Resources and budget usage apply in every active slot [start, finish). "
        "A budget limits total consumption in each period of the stated width, measured from zero. "
        "A predecessor must finish plus its lag before its successor starts. "
        "earliest/latest_finish are optional bounds. Optional finish_cost_per_slot "
        "adds a charge per slot up to the activity's finish. "
        "Use a top-level reservations list for shared resources held between two activity events, including idle time. "
        "A reservation endpoint names an activity, event start or finish, and optional signed offset. "
        "Check all engineering requirements separately against the exported schedule."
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
    "reservation_example": {
        "id": "bay-A-held",
        "start": {"activity": "A", "event": "start"},
        "finish": {"activity": "B", "event": "finish", "offset": 0},
        "resources": {"skid": 1},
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
    raise ValueError("Mode or reservation usage must name declared resources or budgets")
  return {name: integer(value, name) for name, value in data.items()}


def budget_overlap(model, start, finish, left, right, presence, horizon, name):
  """Number of slots in a budget period, zero when this mode is absent."""
  within_start = model.new_int_var(left, horizon, f"{name}:left")
  within_finish = model.new_int_var(0, right, f"{name}:right")
  model.add_max_equality(within_start, [start, left])
  model.add_min_equality(within_finish, [finish, right])
  span = model.new_int_var(0, right - left, f"{name}:span")
  model.add_max_equality(span, [0, within_finish - within_start])
  if presence is None:
    return span
  used = model.new_int_var(0, right - left, f"{name}:used")
  model.add(used == span).only_enforce_if(presence)
  model.add(used == 0).only_enforce_if(~presence)
  return used


def solve(instance, seconds=30):
  from ortools.sat.python import cp_model

  horizon = integer(instance["horizon"], "horizon", 1, 2000)
  capacities = {key(name): integer(v, name) for name, v in instance.get("capacities", {}).items()}
  budgets = {
      key(name): (integer(v["period"], "budget period", 1, horizon), integer(v["limit"], name))
      for name, v in instance.get("budgets", {}).items()
  }
  raw = instance["activities"]
  if not isinstance(raw, list) or not 1 <= len(raw) <= MAX_ACTIVITIES or len(capacities) + len(budgets) > 40:
    raise ValueError(f"Use 1–{MAX_ACTIVITIES} activities and at most 40 resources and budgets")
  ids = [key(item["id"]) for item in raw]
  if len(set(ids)) != len(ids):
    raise ValueError("Activity IDs must be distinct")
  dependencies = {item["id"]: item.get("predecessors", {}) for item in raw}
  for activity, predecessors in dependencies.items():
    if not isinstance(predecessors, dict) or any(p not in dependencies or p == activity for p in predecessors):
      raise ValueError(f"Invalid predecessors for {activity}")
    for lag in predecessors.values():
      integer(lag, "predecessor lag", 0, horizon)

  model = cp_model.CpModel()
  starts, finishes, choices, finish_costs, windows = {}, {}, {}, {}, {}
  resources_by_name, budget_by_period = defaultdict(list), defaultdict(list)
  objective = []
  budget_terms = 0
  for item in raw:
    activity = item["id"]
    earliest = integer(item.get("earliest", 0), "earliest", 0, horizon)
    latest = integer(item.get("latest_finish", horizon), "latest_finish", earliest, horizon)
    windows[activity] = earliest, latest
    start = starts[activity] = model.new_int_var(earliest, latest, f"{activity}:start")
    finish = finishes[activity] = model.new_int_var(earliest, latest, f"{activity}:finish")
    charge = finish_costs[activity] = integer(item.get("finish_cost_per_slot", 0), "finish cost")
    if charge:
      objective.append(charge * finish)
    modes = item["modes"]
    if not isinstance(modes, list) or not 1 <= len(modes) <= 20:
      raise ValueError("Use 1–20 modes per activity")
    names = [key(mode["id"]) for mode in modes]
    if len(set(names)) != len(names):
      raise ValueError(f"Mode IDs must be distinct for {activity}")
    available = []
    for mode, name in zip(modes, names):
      duration = integer(mode["duration"], "duration", 1, horizon)
      cost = integer(mode["cost"], "cost")
      resources = quantities(mode.get("resources", {}), capacities)
      consumption = quantities(mode.get("budgets", {}), budgets)
      if duration <= latest - earliest and all(v <= capacities[r] for r, v in resources.items()):
        available.append((name, duration, cost, resources, consumption))
    if not available:
      return {"status": "infeasible", "reason": "No mode fits the time or resource limits", "activities": [activity]}

    choices[activity] = []
    for name, duration, cost, resources, consumption in available:
      tag = f"{activity}:{name}"
      presence = model.new_bool_var(tag) if len(available) > 1 else None
      if presence is None:
        interval = model.new_interval_var(start, duration, finish, tag)
        objective.append(cost)
      else:
        interval = model.new_optional_interval_var(start, duration, finish, presence, tag)
        objective.append(cost * presence)
      choices[activity].append((name, duration, cost, resources, consumption, presence))

      for resource, demand in resources.items():
        if demand:
          resources_by_name["capacity", resource].append((interval, demand))
      for budget, demand in consumption.items():
        if not demand:
          continue
        width, _ = budgets[budget]
        if width == 1:
          resources_by_name["budget", budget].append((interval, demand))
          continue
        for period in range(earliest // width, (latest - 1) // width + 1):
          budget_terms += 1
          if budget_terms > MAX_BUDGET_TERMS:
            raise ValueError("Too many period-budget terms. Tighten activity windows or reduce modes")
          left, right = period * width, min((period + 1) * width, horizon)
          used = budget_overlap(model, start, finish, left, right, presence,
                                horizon, f"{tag}:{budget}:{period}")
          budget_by_period[budget, period].append(used * demand)
    if len(available) > 1:
      model.add_exactly_one(choice[-1] for choice in choices[activity])

  for activity, predecessors in dependencies.items():
    for previous, lag in predecessors.items():
      model.add(starts[activity] >= finishes[previous] + lag)

  def endpoint(spec):
    name = spec["activity"]
    event = spec["event"]
    if name not in starts or event not in ("start", "finish"):
      raise ValueError("Reservation endpoints must name a known activity and a start or finish event")
    return name, event, integer(spec.get("offset", 0), "reservation offset", -horizon, horizon)

  reservations = instance.get("reservations", [])
  if not isinstance(reservations, list) or len(reservations) > MAX_RESERVATIONS:
    raise ValueError(f"Use at most {MAX_RESERVATIONS} resource reservations")
  held = {}
  for item in reservations:
    name = key(item["id"])
    if name in held:
      raise ValueError("Reservation IDs must be distinct")
    left, right = endpoint(item["start"]), endpoint(item["finish"])
    resources = quantities(item["resources"], capacities)
    if not any(resources.values()):
      raise ValueError("Each reservation must consume a positive resource quantity")
    start_var = starts[left[0]] if left[1] == "start" else finishes[left[0]]
    finish_var = starts[right[0]] if right[1] == "start" else finishes[right[0]]
    start = model.new_int_var(0, horizon, f"{name}:held_from")
    finish = model.new_int_var(0, horizon, f"{name}:held_until")
    model.add(start == start_var + left[2])
    model.add(finish == finish_var + right[2])
    duration = model.new_int_var(0, horizon, f"{name}:held_duration")
    interval = model.new_interval_var(start, duration, finish, f"{name}:held")
    for resource, demand in resources.items():
      if demand:
        resources_by_name["capacity", resource].append((interval, demand))
    held[name] = left, right, resources

  for (kind, resource), entries in resources_by_name.items():
    intervals, demands = zip(*entries)
    limit = capacities[resource] if kind == "capacity" else budgets[resource][1]
    model.add_cumulative(intervals, demands, limit)
  for (budget, _), terms in budget_by_period.items():
    model.add(sum(terms) <= budgets[budget][1])

  model.minimize(sum(objective))
  solver = cp_model.CpSolver()
  solver.parameters.max_time_in_seconds = seconds
  solver.parameters.num_search_workers = 2
  state = solver.solve(model)
  if state == cp_model.INFEASIBLE:
    return {"status": "infeasible"}
  if state == cp_model.UNKNOWN:
    return {"status": "time_limit"}
  if state not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    return {"status": "unavailable", "reason": f"CP-SAT returned {solver.status_name(state)}"}

  # Recheck the solved intervals against the supplied inputs before returning them.
  schedule = {}
  events, consumption = defaultdict(Counter), Counter()
  for activity, modes in choices.items():
    [(mode, duration, cost, resources, budget_usage, _)] = [
        choice for choice in modes if choice[-1] is None or solver.boolean_value(choice[-1])
    ]
    start, finish = solver.value(starts[activity]), solver.value(finishes[activity])
    earliest, latest = windows[activity]
    if not earliest <= start <= finish <= latest or finish - start != duration:
      return {"status": "unavailable", "reason": "Candidate violates an activity time window or duration"}
    schedule[activity] = {
        "activity": activity, "mode": mode, "start": start, "finish": finish,
        "cost": cost + finish * finish_costs[activity],
    }
    for resource, demand in resources.items():
      events[resource][start] += demand
      events[resource][finish] -= demand
    for budget, demand in budget_usage.items():
      width, _ = budgets[budget]
      for period in range(start // width, (finish - 1) // width + 1):
        overlap = min(finish, (period + 1) * width) - max(start, period * width)
        consumption[budget, period] += overlap * demand

  for activity, predecessors in dependencies.items():
    if any(schedule[activity]["start"] < schedule[p]["finish"] + lag for p, lag in predecessors.items()):
      return {"status": "unavailable", "reason": "Candidate violates precedence"}

  reserved = []
  for name, (left, right, resources) in held.items():
    start = schedule[left[0]][left[1]] + left[2]
    finish = schedule[right[0]][right[1]] + right[2]
    if not 0 <= start <= finish <= horizon:
      return {"status": "unavailable", "reason": "Candidate violates a reservation time window"}
    for resource, demand in resources.items():
      events[resource][start] += demand
      events[resource][finish] -= demand
    reserved.append({"id": name, "start": start, "finish": finish, "resources": resources})
  for resource, changes in events.items():
    demand = 0
    for slot in sorted(changes):
      demand += changes[slot]
      if demand > capacities[resource]:
        return {"status": "unavailable", "reason": "Candidate exceeds a shared resource limit"}
  if any(amount > budgets[budget][1] for (budget, _), amount in consumption.items()):
    return {"status": "unavailable", "reason": "Candidate exceeds a period budget"}

  cost = sum(row["cost"] for row in schedule.values())
  gap = max(0.0, cost - solver.best_objective_bound) / max(1, cost)
  result = {
      "status": "optimal" if state == cp_model.OPTIMAL else "feasible",
      "cost": cost,
      "gap": gap,
      "schedule": list(schedule.values()),
  }
  if reserved:
    result["reservations"] = reserved
  return result


if __name__ == "__main__":
  try:
    payload = json.load(sys.stdin)
    print(json.dumps(SCHEMA if payload.get("schema") else solve(payload["instance"]), allow_nan=False))
  except (ValueError, TypeError, AttributeError, KeyError) as exc:
    sys.exit(f"Invalid schedule input: {exc}")
