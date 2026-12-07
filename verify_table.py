"""Check task-derived table constraints against candidates and exported files."""

import base64
from collections import defaultdict
from contextlib import contextmanager
import csv
from decimal import Decimal, InvalidOperation, localcontext
import io
from itertools import groupby
import json
from pathlib import PurePosixPath
import re
import sys
import zipfile

from openpyxl import load_workbook
from openpyxl.utils.cell import coordinate_to_tuple

MAX_TABLE_BYTES = 10_000_000
MAX_ROWS = 20_000
MAX_COLUMNS = 512
MAX_FINDINGS = 20


def table_bytes(ref: dict, encoded: str) -> tuple[str, bytes]:
  data = base64.b64decode(encoded, validate=True)
  name = ref["path"]
  if ref.get("member"):
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
      matches = [info for info in archive.infolist() if info.filename == ref["member"]]
      if len(matches) != 1 or matches[0].is_dir():
        raise ValueError("Expected one file at the exact ZIP member name")
      if matches[0].file_size > MAX_TABLE_BYTES:
        raise ValueError("ZIP member exceeds the table size limit")
      data = archive.read(matches[0])
    name += "!" + ref["member"]
  return name, data


@contextmanager
def worksheet(ref: dict, data: bytes):
  # Bound decompressed workbook data before parsing cached cell values.
  with zipfile.ZipFile(io.BytesIO(data)) as workbook_zip:
    if sum(i.file_size for i in workbook_zip.infolist()) > 32 * 1024 * 1024:
      raise ValueError("Workbook exceeds the uncompressed size limit")
  workbook = load_workbook(io.BytesIO(data), read_only=True, data_only=True,
                           keep_links=False)
  try:
    sheet = ref.get("sheet")
    if not sheet:
      if len(workbook.sheetnames) != 1:
        raise ValueError("Choose the exact sheet name for a multi-sheet workbook")
      sheet = workbook.sheetnames[0]
    selected = workbook[sheet]
    if selected.max_column and selected.max_column > MAX_COLUMNS:
      raise ValueError("Worksheet exceeds the supported column count")
    yield selected
  finally:
    workbook.close()


def table(ref: dict, encoded: str) -> tuple[str, list[tuple[int, dict]]]:
  name, data = table_bytes(ref, encoded)
  suffix = PurePosixPath(name).suffix.lower()
  header_row = ref.get("headerRow", 1)
  if not 1 <= header_row <= MAX_ROWS:
    raise ValueError("headerRow is outside the supported table range")
  if suffix == ".xlsx":
    with worksheet(ref, data) as sheet:
      return name + "#" + sheet.title, rows(sheet.values, header_row)
  if suffix != ".csv" or ref.get("sheet"):
    raise ValueError("Select a CSV or XLSX table")
  return name, rows(csv.reader(io.StringIO(data.decode("utf-8-sig"), newline="")), header_row)


def rows(values, header_row: int) -> list[tuple[int, dict]]:
  headers = None
  result = []
  for number, cells in enumerate(values, 1):
    if number < header_row:
      continue
    if number > MAX_ROWS:
      raise ValueError("Table exceeds the row limit")
    if number == header_row:
      headers = [str(cell).strip() if cell is not None else "" for cell in cells]
      named = [cell for cell in headers if cell]
      if not named or len(named) != len(set(named)):
        raise ValueError("Table headers must contain unique named columns")
      continue
    if any(cell is not None and str(cell).strip() for cell in cells):
      result.append((number, {key: val for key, val in zip(headers, cells) if key}))
  if not result:
    raise ValueError("No data rows to verify")
  return result


def number(row: dict, column: str) -> Decimal:
  raw = str(row.get(column, "")).strip()
  try:
    value = Decimal(raw)
    if (not value.is_finite() or len(raw) > 64 or
        not -100 <= value.as_tuple().exponent <= 100):
      raise ValueError()
    return value
  except (InvalidOperation, ValueError):
    raise ValueError(f"Column {column!r} needs a finite numeric value, got {raw!r}") from None


def factor_cell(ref: dict, encoded: str, address: str) -> tuple[str, Decimal]:
  name, data = table_bytes(ref, encoded)
  if PurePosixPath(name).suffix.lower() != ".xlsx":
    raise ValueError("The reported factor must be a cell in an XLSX workbook")
  if not re.fullmatch(r"[A-Za-z]{1,3}[1-9][0-9]{0,4}", address):
    raise ValueError("Choose a single XLSX cell such as B5")
  row, column = coordinate_to_tuple(address.upper())
  if not 1 <= row <= MAX_ROWS or not 1 <= column <= MAX_COLUMNS:
    raise ValueError("Present value cell is outside the supported worksheet range")
  with worksheet(ref, data) as sheet:
    value = sheet.cell(row, column).value
    return f"{name}#{sheet.title}!{address.upper()}", number({address: value}, address)


def tolerance_for(rule: dict) -> Decimal:
  tolerance = number({"tolerance": rule.get("tolerance", "0")}, "tolerance")
  if tolerance < 0:
    raise ValueError("Tolerance must be non-negative")
  return tolerance


def nonnegative(values: dict, field: str) -> Decimal:
  value = number(values, field)
  if value < 0:
    raise ValueError(f"{field} must be non-negative")
  return value


def efficiency(values: dict, field: str) -> Decimal:
  value = number(values, field)
  if not 0 < value <= 1:
    raise ValueError(f"{field} must be a fraction in (0, 1]")
  return value


def peak_power(rule: dict) -> dict[str, Decimal]:
  chiller, fan, pump = (rule[key] for key in ("chiller", "fan", "pump"))
  cop = number(chiller, "effectiveCop")
  if cop <= 0:
    raise ValueError("effectiveCop must be positive")
  fans = nonnegative(fan, "activeCount")
  if fans != fans.to_integral_value():
    raise ValueError("activeCount must be a whole number")
  # W = (mÂ³/s) Ã— Pa. Fan input uses kW of shaft power per active unit.
  return {
      "chiller": nonnegative(chiller, "thermalLoadKw") / cop,
      "fan": fans * nonnegative(fan, "shaftKwPerFan") * nonnegative(fan, "powerFraction")
      / efficiency(fan, "driveEfficiency"),
      "pump": nonnegative(pump, "flowM3S") * nonnegative(pump, "pressureDropPa")
      / (1000 * efficiency(pump, "combinedEfficiency")),
  }


def check_capacity(candidate, limits, rule: dict, fail) -> None:
  """Compare overlapping demands on half-open intervals against source limits."""
  capacity = {}
  for line, row in limits:
    raw = row.get(rule["limitResource"])
    resource = str(raw).strip() if raw is not None else ""
    if not resource or resource in capacity:
      raise ValueError(f"Capacity source row {line} has a missing or duplicate resource")
    capacity[resource] = (line, nonnegative(row, rule["limit"]))

  events = defaultdict(list)
  for line, row in candidate:
    raw = row.get(rule["resource"])
    resource = str(raw).strip() if raw is not None else ""
    if resource not in capacity:
      raise ValueError(f"No source capacity for resource {resource!r} on candidate row {line}")
    start = number(row, rule["start"])
    finish = number(row, rule["finish"])
    demand = nonnegative(row, rule["demand"])
    if finish < start:
      raise ValueError(f"Candidate row {line} finishes before it starts")
    if finish > start and demand:
      events[resource].append((start, line, demand))
      events[resource].append((finish, line, demand.copy_negate()))

  with localcontext() as ctx:
    ctx.prec = 320
    for resource, changes in events.items():
      limit_row, limit = capacity[resource]
      active = set()
      total = Decimal(0)
      previous = None
      for time, at_time in groupby(sorted(changes), key=lambda event: event[0]):
        if previous is not None and total > limit:
          fail(resource=resource, start=str(previous), finish=str(time),
               actual=str(total), limit=str(limit), unit=rule["unit"],
               limit_row=limit_row, candidate_rows=sorted(active)[:MAX_FINDINGS])
        for _, line, delta in at_time:
          total += delta
          if delta > 0:
            active.add(line)
          else:
            active.remove(line)
        previous = time


def check(payload: dict) -> dict:
  rule = payload["rule"]
  kind = rule["kind"]
  if kind == "present_value":
    location, reported_factor = factor_cell(
        payload["candidate"], payload["candidate_data"], rule["reportedCell"],
    )
  else:
    location, candidate = table(payload["candidate"], payload["candidate_data"])
  findings = []
  count = 0
  calculation = None

  def fail(**finding):
    nonlocal count
    count += 1
    if len(findings) < MAX_FINDINGS:
      findings.append(finding)

  if kind == "precedence":
    source, dependencies = table(rule["dependencies"], payload["source_data"])
    schedule = {}
    for line, row in candidate:
      key = str(row.get(rule["id"], "") or "").strip()
      if not key or key in schedule:
        raise ValueError(f"{location}:{line} has a missing or duplicate activity ID")
      schedule[key] = line, number(row, rule["start"]), number(row, rule["finish"])
    for line, row in dependencies:
      preceding = str(row.get(rule["predecessor"], "") or "").strip()
      following = str(row.get(rule["successor"], "") or "").strip()
      if not preceding or not following:
        raise ValueError(f"{source}:{line} has an incomplete dependency")
      if preceding not in schedule or following not in schedule:
        fail(source=f"{source}:{line}", predecessor=preceding, successor=following,
             reason="Activity missing from candidate")
        continue
      successor_line, start, _ = schedule[following]
      _, _, finish = schedule[preceding]
      if start < finish:
        fail(source=f"{source}:{line}", row=successor_line, predecessor=preceding,
             successor=following, actual_start=str(start), minimum_start=str(finish))
    checked = len(dependencies)
  elif kind == "concurrent_capacity":
    source, limits = table(rule["capacities"], payload["source_data"])
    check_capacity(candidate, limits, rule, fail)
    checked = len(candidate)
  elif kind == "period_budget":
    source, limits = table(rule["capacities"], payload["source_data"])
    ceilings = {}
    for line, row in limits:
      period = str(row.get(rule["limitPeriod"], "")).strip()
      if not period or period in ceilings:
        raise ValueError(f"{source}:{line} has an empty or repeated budget period")
      ceilings[period] = (line, nonnegative(row, rule["limit"]))
    totals = defaultdict(Decimal)
    with localcontext() as ctx:
      ctx.prec = 320
      for line, row in candidate:
        period = str(row.get(rule["period"], "")).strip()
        if period not in ceilings:
          raise ValueError(f"{location}:{line} has no corresponding source budget period")
        totals[period] += nonnegative(row, rule["quantity"])
    for period, actual in totals.items():
      line, limit = ceilings[period]
      if actual > limit:
        fail(source=f"{source}:{line}", period=period, actual=str(actual),
             limit=str(limit), unit=rule["unit"])
    checked = len(totals)
  elif kind == "sum":
    source = rule["sourceLocation"]
    expected = number(rule, "expected")
    tolerance = tolerance_for(rule)
    with localcontext() as ctx:
      ctx.prec = 320
      actual = sum(number(row, rule["column"]) for _, row in candidate)
      if abs(actual - expected) > tolerance:
        fail(column=rule["column"], actual=str(actual), expected=str(expected),
             tolerance=str(tolerance))
    checked = len(candidate)
  elif kind == "peak_power":
    source = rule["sourceLocation"]
    tolerance = tolerance_for(rule)
    line = rule["row"]
    row = next((row for number_, row in candidate if number_ == line), None)
    if row is None:
      raise ValueError(f"{location}:{line} is not a populated scenario row")
    with localcontext() as ctx:
      ctx.prec = 50
      powers = peak_power(rule)
      powers["total"] = sum(powers.values())
      limit = nonnegative(rule, "limitKw")
      for component, expected in powers.items():
        column = rule["columns"][component]
        actual = number(row, column)
        if abs(actual - expected) > tolerance:
          fail(row=line, column=column, actual_kw=str(actual), expected_kw=str(expected),
               tolerance_kw=str(tolerance))
      if powers["total"] > limit:
        fail(row=line, source=rule["limitSource"], reason="Recomputed demand exceeds the limit",
             actual_kw=str(powers["total"]), limit_kw=str(limit))
    calculation = {"row": line, "recomputed_kw": {k: str(v) for k, v in powers.items()},
                   "limit_kw": str(limit), "limit_source": rule["limitSource"]}
    checked = 1
  elif kind == "present_value":
    source = rule["sourceLocation"]
    tolerance = tolerance_for(rule)
    study = nonnegative(rule, "studyCumulative")
    delay = nonnegative(rule, "delayCumulative")
    if study < delay:
      raise ValueError("The delay factor exceeds the cumulative study factor")
    with localcontext() as ctx:
      ctx.prec = 320
      expected = study - delay
      if abs(reported_factor - expected) > tolerance:
        fail(cell=rule["reportedCell"], actual=str(reported_factor), expected=str(expected),
             tolerance=str(tolerance))
    calculation = {"study_cumulative": str(study), "delay_cumulative": str(delay),
                   "expected": str(expected), "actual": str(reported_factor)}
    checked = 1
  else:
    raise ValueError("Unknown verification rule")
  report = {"status": "fail" if count else "pass", "rule": kind,
            "candidate": location, "source": source, "input_rows_checked": checked,
            "failure_count": count, "findings": findings}
  if calculation is not None:
    report["calculation"] = calculation
  return report


if __name__ == "__main__":
  if sys.platform == "linux":
    import resource
    resource.setrlimit(resource.RLIMIT_AS, (1 << 30, 1 << 30))
  try:
    print(json.dumps(check(json.load(sys.stdin))))
  except (ValueError, OSError, MemoryError, KeyError, zipfile.BadZipFile, csv.Error) as exc:
    print(json.dumps({"status": "unchecked", "reason": str(exc)[:1000]}))
