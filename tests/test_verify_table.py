"""Synthetic scenarios for source-derived power and LCC checks."""

import base64
from io import BytesIO
import unittest
from zipfile import ZipFile

from openpyxl import Workbook

import verify_table


COLUMNS = {"chiller": "Chiller", "fan": "Fans", "pump": "Pump", "total": "Total"}
DEMAND = {
    "kind": "peak_power",
    "row": 3,
    "columns": COLUMNS,
    "chiller": {"thermalLoadKw": "550", "effectiveCop": "5"},
    "fan": {"activeCount": 3, "shaftKwPerFan": "10", "powerFraction": "0.48",
            "driveEfficiency": "0.8"},
    "pump": {"flowM3S": "0.1", "pressureDropPa": "240000", "combinedEfficiency": "0.8"},
    "limitKw": "160",
    "limitSource": "Synthetic distribution schedule, panel 4",
    "sourceLocation": "Synthetic plant spec, summer design scenario",
}
PV = {
    "kind": "present_value",
    "reportedCell": "B1",
    "studyCumulative": "14.8",
    "delayCumulative": "1.0",
    "sourceLocation": "Synthetic discount table, cumulative series, years 20 and 1",
}


def package(peak, factor):
  workbook = Workbook()
  sheet = workbook.active
  sheet.title = "Operating points"
  sheet.append(list(COLUMNS.values()))
  sheet.append([40, 10, 15, 65])
  sheet.append(peak)
  sheet = workbook.create_sheet("Economics")
  sheet.append(["ElectricityFactor", factor])  # A key/value sheet can start at row 1.
  stream = BytesIO()
  workbook.save(stream)
  archive = BytesIO()
  with ZipFile(archive, "w") as zip_file:
    zip_file.writestr("tables/Plant.xlsx", stream.getvalue())
  return base64.b64encode(archive.getvalue()).decode("ascii")


class TableRuleTests(unittest.TestCase):
  def check(self, rule, peak=(110, 18, 30, 158), factor=13.8):
    sheet = "Economics" if rule["kind"] == "present_value" else "Operating points"
    return verify_table.check({
        "candidate": {"path": "/workspace/final.zip", "member": "tables/Plant.xlsx",
                      "sheet": sheet},
        "candidate_data": package(peak, factor),
        "rule": rule,
    })

  def test_peak_recomputes_components_on_exact_saved_row(self):
    result = self.check(DEMAND)
    self.assertEqual(result["status"], "pass")
    self.assertEqual(result["input_rows_checked"], 1)
    self.assertEqual(result["calculation"]["row"], 3)
    self.assertEqual(float(result["calculation"]["recomputed_kw"]["total"]), 158)

  def test_peak_catches_underreported_power_and_capacity_breach(self):
    result = self.check(dict(DEMAND, limitKw="155"), peak=(100, 18, 30, 148))
    self.assertEqual(result["status"], "fail")
    self.assertEqual([f.get("column") for f in result["findings"]], ["Chiller", "Total", None])
    self.assertEqual(result["findings"][-1]["source"], DEMAND["limitSource"])
    self.assertEqual(float(result["findings"][-1]["actual_kw"]), 158)

  def test_rounding_tolerance_does_not_relax_capacity_limit(self):
    result = self.check(dict(DEMAND, limitKw="157.99", tolerance="0.1"),
                        peak=(110, 18, 30, 157.95))
    self.assertEqual(result["status"], "fail")
    self.assertEqual(result["failure_count"], 1)
    self.assertEqual(result["findings"][0]["limit_kw"], "157.99")
    self.assertEqual(self.check(dict(DEMAND, limitKw="158"))["status"], "pass")

  def test_peak_reports_invalid_inputs_and_unknown_scenario(self):
    for rule, message in (
        (dict(DEMAND, chiller=dict(DEMAND["chiller"], effectiveCop="0")), "effectiveCop"),
        (dict(DEMAND, pump=dict(DEMAND["pump"], combinedEfficiency="80")), "combinedEfficiency"),
        (dict(DEMAND, row=200), "populated scenario row"),
    ):
      with self.subTest(message=message), self.assertRaisesRegex(ValueError, message):
        self.check(rule)

  def test_present_value_opens_headerless_workbook_member(self):
    result = self.check(PV)
    self.assertEqual(result["status"], "pass")
    self.assertEqual(result["calculation"]["expected"], "13.8")
    self.assertEqual(result["candidate"], "/workspace/final.zip!tables/Plant.xlsx#Economics!B1")

  def test_present_value_catches_omitted_delay(self):
    result = self.check(PV, factor=14.8)
    self.assertEqual(result["status"], "fail")
    self.assertEqual(result["findings"][0]["cell"], "B1")
    self.assertEqual(result["findings"][0]["actual"], "14.8")
    self.assertEqual(self.check(dict(PV, delayCumulative="0"), factor=14.8)["status"], "pass")

  def test_present_value_rejects_unusable_inputs(self):
    for rule, factor, message in (
        (dict(PV, delayCumulative="15"), 13.8, "delay factor exceeds"),
        (dict(PV, reportedCell="B20001"), 13.8, "outside the supported worksheet range"),
        (PV, "=14.8-1", "finite numeric value"),  # No cached result in this fixture.
    ):
      with self.subTest(message=message), self.assertRaisesRegex(ValueError, message):
        self.check(rule, factor=factor)

  def capacity(self, intervals, limits=b"pool,capacity\nNorth,4\nSouth,2\n"):
    return verify_table.check({
        "candidate": {"path": "plan.csv"},
        "candidate_data": base64.b64encode(b"resource,start,end,units\n" + intervals).decode(),
        "source_data": base64.b64encode(limits).decode(),
        "rule": dict(kind="concurrent_capacity", capacities={"path": "limits.csv"},
                     resource="resource", start="start", finish="end", demand="units",
                     limitResource="pool", limit="capacity", unit="pallets"),
    })

  def test_capacity_sums_overlaps_but_not_touching_intervals_or_other_resources(self):
    intervals = b"North,0,2,4\nNorth,2,3,4\nSouth,1,3,2\n"
    self.assertEqual(self.capacity(intervals)["status"], "pass")
    result = self.capacity(intervals + b"North,1,2,1\n")
    self.assertEqual(result["status"], "fail")
    self.assertEqual(result["failure_count"], 1)
    self.assertEqual(result["findings"], [
        dict(resource="North", start="1", finish="2", actual="5", limit="4",
             unit="pallets", limit_row=2, candidate_rows=[2, 5]),
    ])

  def test_capacity_leaves_unknown_source_and_invalid_interval_unchecked(self):
    for intervals, error in (
        (b"Other,0,1,2\n", "No source capacity"),
        (b"North,2,1,2\n", "finishes before"),
        (b"North,0,1,-2\n", "non-negative"),
    ):
      with self.subTest(intervals=intervals):
        with self.assertRaisesRegex(ValueError, error):
          self.capacity(intervals)

  def test_existing_sum_and_precedence_csv_rules(self):
    candidate_data = base64.b64encode(b"id,start,finish\nA,0,2\nB,2,3\n").decode()
    source_data = base64.b64encode(b"previous,next\nA,B\n").decode()
    request = dict(candidate={"path": "candidate.csv"}, candidate_data=candidate_data,
                   source_data=source_data)
    total = dict(kind="sum", column="finish", expected="5", sourceLocation="Test total")
    link = dict(kind="precedence", dependencies={"path": "source.csv"}, id="id",
                start="start", finish="finish", predecessor="previous", successor="next")
    for rule in (total, link):
      with self.subTest(rule=rule["kind"]):
        self.assertEqual(verify_table.check(dict(request, rule=rule))["status"], "pass")


if __name__ == "__main__":
  unittest.main()
