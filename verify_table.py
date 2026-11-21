"""Check task-derived table constraints against candidates and exported files."""

import base64
import csv
from decimal import Decimal, InvalidOperation, localcontext
import io
import json
from pathlib import PurePosixPath
import sys
import zipfile

from openpyxl import load_workbook

MAX_TABLE_BYTES = 10_000_000
MAX_ROWS = 20_000
MAX_FINDINGS = 20


def table(ref: dict, encoded: str) -> tuple[str, list[tuple[int, dict]]]:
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
  suffix = PurePosixPath(name).suffix.lower()
  header_row = ref.get("headerRow", 1)
  if not 1 <= header_row <= MAX_ROWS:
    raise ValueError("headerRow is outside the supported table range")
  if suffix == ".xlsx":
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
      if workbook[sheet].max_column and workbook[sheet].max_column > 512:
        raise ValueError("Worksheet exceeds the supported column count")
      return name + "#" + sheet, rows(workbook[sheet].values, header_row)
    finally:
      workbook.close()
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


def check(payload: dict) -> dict:
  rule = payload["rule"]
  location, candidate = table(payload["candidate"], payload["candidate_data"])
  findings = []
  count = 0

  def fail(**finding):
    nonlocal count
    count += 1
    if len(findings) < MAX_FINDINGS:
      findings.append(finding)

  if rule["kind"] == "precedence":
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
  elif rule["kind"] == "sum":
    source = rule["sourceLocation"]
    expected = number(rule, "expected")
    tolerance = number({"tolerance": rule.get("tolerance", "0")}, "tolerance")
    if tolerance < 0:
      raise ValueError("Tolerance must be non-negative")
    with localcontext() as ctx:
      ctx.prec = 320
      actual = sum(number(row, rule["column"]) for _, row in candidate)
      if abs(actual - expected) > tolerance:
        fail(column=rule["column"], actual=str(actual), expected=str(expected),
             tolerance=str(tolerance))
    checked = len(candidate)
  else:
    raise ValueError("Unknown verification rule")
  return {"status": "fail" if count else "pass", "rule": rule["kind"],
          "candidate": location, "source": source, "input_rows_checked": checked,
          "failure_count": count, "findings": findings}


if __name__ == "__main__":
  if sys.platform == "linux":
    import resource
    resource.setrlimit(resource.RLIMIT_AS, (1 << 30, 1 << 30))
  try:
    print(json.dumps(check(json.load(sys.stdin))))
  except (ValueError, OSError, MemoryError, KeyError, zipfile.BadZipFile, csv.Error) as exc:
    print(json.dumps({"status": "unchecked", "reason": str(exc)[:1000]}))
