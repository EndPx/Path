"""Compare computed task-side solver example metrics to source values."""

from decimal import Decimal, localcontext
import json
import sys

from verify_table import nonnegative, number


def compare(request: dict) -> dict:
  report = {
      "status": "unchecked",
      "runner": request["runner"],
      "source": request["sourceLocation"],
  }
  try:
    expected = {}
    for spec in request["metrics"]:
      key = spec["key"]
      if key in expected:
        raise ValueError(f"Duplicate expected metric {key!r}")
      expected[key] = spec["unit"], number(spec, "expected"), nonnegative(spec, "tolerance")
    if not expected:
      raise ValueError("Supply at least one expected metric from the source")

    execution = request["execution"]
    if execution.get("timed_out"):
      raise ValueError("Example runner timed out")
    if execution.get("truncated"):
      raise ValueError("Example runner output was truncated")
    if execution.get("exit_code") != 0:
      detail = (execution.get("output") or "").strip()[-600:]
      raise ValueError(f"Example runner exited {execution.get('exit_code')}: {detail}")
    try:
      results = json.loads(execution.get("output") or "", parse_float=Decimal)
    except (ValueError, TypeError):
      raise ValueError("Example runner must emit one JSON object of computed metrics") from None
    if not isinstance(results, dict):
      raise ValueError("Example runner must emit one JSON object of computed metrics")
  except (ValueError, KeyError) as exc:
    return {**report, "reason": str(exc)}

  metrics = []
  for key, (unit, target, tolerance) in expected.items():
    finding = {"key": key, "unit": unit, "expected": str(target), "tolerance": str(tolerance)}
    result = results.get(key)
    if not isinstance(result, dict):
      metrics.append({**finding, "status": "unchecked", "reason": "Missing computed metric"})
      continue
    actual_unit = result.get("unit")
    if not isinstance(actual_unit, str) or not actual_unit.strip():
      metrics.append({**finding, "status": "unchecked", "reason": "Missing unit"})
      continue
    if actual_unit.strip() != unit:
      metrics.append({**finding, "status": "fail", "reason": "Unit mismatch", "actual_unit": actual_unit})
      continue
    try:
      actual = number(result, "value")
    except ValueError as exc:
      metrics.append({**finding, "status": "unchecked", "reason": str(exc)})
      continue
    with localcontext() as ctx:
      ctx.prec = 320
      delta = abs(actual - target)
    metrics.append({**finding, "status": "fail" if delta > tolerance else "pass",
                    "actual": str(actual), "absolute_error": str(delta)})

  states = {metric["status"] for metric in metrics}
  report["status"] = "fail" if "fail" in states else "unchecked" if "unchecked" in states else "pass"
  report["metrics"] = metrics
  return report


if __name__ == "__main__":
  print(json.dumps(compare(json.load(sys.stdin))))
