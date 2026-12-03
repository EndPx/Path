"""Synthetic IFC cases for the site completion check."""

import asyncio
import json
from pathlib import Path
import tempfile
import unittest

import ifcopenshell
import ifcopenshell.guid

import completion_check
import taskbridge
import verify_site_ifc


def fixture(path, road_points, *, indexed=False, millimetres=False, width=2):
  ifc = ifcopenshell.file(schema="IFC4")
  create = ifc.create_entity
  guid = ifcopenshell.guid.new
  scale = 1000 if millimetres else 1

  def point(*coords):
    return create("IfcCartesianPoint", tuple(float(value * scale) for value in coords))

  origin = create("IfcAxis2Placement3D", Location=point(0, 0, 0))
  context = create(
      "IfcGeometricRepresentationContext",
      ContextType="Model", CoordinateSpaceDimension=3, Precision=1e-6,
      WorldCoordinateSystem=origin,
  )
  unit = create("IfcSIUnit", UnitType="LENGTHUNIT", Prefix="MILLI" if millimetres else None, Name="METRE")
  project = create(
      "IfcProject", GlobalId=guid(), Name="Synthetic site",
      RepresentationContexts=[context], UnitsInContext=create("IfcUnitAssignment", Units=[unit]),
  )
  site = create("IfcSite", GlobalId=guid(), Name="Synthetic site", CompositionType="ELEMENT")
  points = [(0, 0), (4, 0), (4, 4), (0, 4), (0, 0)]
  if indexed:
    coords = [tuple(float(value * scale) for value in point) for point in points]
    curve = create(
        "IfcIndexedPolyCurve",
        Points=create("IfcCartesianPointList2D", CoordList=coords),
        Segments=[create("IfcLineIndex", (1, 2, 3, 4, 5))],
    )
  else:
    curve = create("IfcPolyline", Points=[point(*xy) for xy in points])
  profile = create("IfcArbitraryClosedProfileDef", ProfileType="AREA", OuterCurve=curve)
  solid = create(
      "IfcExtrudedAreaSolid", SweptArea=profile, Position=origin,
      ExtrudedDirection=create("IfcDirection", (0., 0., 1.)), Depth=3. * scale,
  )
  shape = create(
      "IfcShapeRepresentation", ContextOfItems=context,
      RepresentationIdentifier="Body", RepresentationType="SweptSolid", Items=[solid],
  )
  placement = create("IfcLocalPlacement", RelativePlacement=create("IfcAxis2Placement3D", Location=point(2, 2, 0)))
  building = create(
      "IfcBuilding", GlobalId=guid(), Name="B1", CompositionType="ELEMENT",
      ObjectPlacement=placement,
      Representation=create("IfcProductDefinitionShape", Representations=[shape]),
  )
  create("IfcRelAggregates", GlobalId=guid(), RelatingObject=project, RelatedObjects=[site])
  create("IfcRelAggregates", GlobalId=guid(), RelatingObject=site, RelatedObjects=[building])
  network = {"networks": [
      {"id": "R1", "type": "road", "width_m": width, "geom": road_points},
      {"id": "C1", "type": "mv_power", "geom": [[0, 3], [8, 3]]},
  ]}
  prop = create(
      "IfcPropertySingleValue", Name="json",
      NominalValue=create("IfcText", json.dumps(network)),
  )
  pset = create("IfcPropertySet", GlobalId=guid(), Name="DCD_Networks", HasProperties=[prop])
  create(
      "IfcRelDefinesByProperties", GlobalId=guid(), RelatedObjects=[site],
      RelatingPropertyDefinition=pset,
  )
  ifc.write(str(path))


class SiteGeometryTests(unittest.TestCase):
  def inspect_fixture(self, road_points, **options):
    with tempfile.TemporaryDirectory() as folder:
      path = Path(folder) / "synthetic.ifc"
      fixture(path, road_points, **options)
      return verify_site_ifc.inspect(str(path))

  def test_crosses_centerline(self):
    result = self.inspect_fixture([[0, 3], [8, 3]])
    self.assertEqual(result["status"], "failed")
    self.assertEqual(result["conflicts"], [{"road": "R1", "building": "B1", "overlap_m2": 8.0}])

  def test_width_only_overlap_with_indexed_curve(self):
    result = self.inspect_fixture([[0, 1.5], [8, 1.5]], indexed=True)
    self.assertEqual(result["status"], "failed")
    self.assertEqual(result["conflicts"][0]["overlap_m2"], 2.0)

  def test_boundary_contact_and_flat_end_are_clear(self):
    for points in ([[0, 1], [8, 1]], [[0, 4], [2, 4]]):
      with self.subTest(points=points):
        result = self.inspect_fixture(points)
        self.assertEqual(result["status"], "passed")
        self.assertEqual((result["road_count"], result["footprint_count"]), (1, 1))

  def test_translated_millimetre_model_uses_metre_road_coordinates(self):
    result = self.inspect_fixture([[0, 3], [8, 3]], indexed=True, millimetres=True)
    self.assertEqual(result["conflicts"][0]["overlap_m2"], 8.0)

  def test_malformed_road_width_is_a_failure(self):
    result = self.inspect_fixture([[0, 3], [8, 3]], width=0)
    self.assertEqual(result["status"], "failed")
    self.assertIn("R1", result["reason"])
    self.assertIn("width_m", result["reason"])


class SiteCompletionTests(unittest.IsolatedAsyncioTestCase):
  instruction = (
      "Put the site roads in DCD_Networks. Route the road around the building. "
      "Submit `submission/campus.ifc`."
  )
  deliverable = "/filesystem/synthetic-brief/submission/campus.ifc"
  scratch = "/filesystem/synthetic-brief/work/campus.ifc"

  async def test_review_checks_declared_file_and_emits_repair_feedback(self):
    with tempfile.TemporaryDirectory() as folder:
      broken = Path(folder) / "crossing.ifc"
      fixed = Path(folder) / "clear.ifc"
      fixture(broken, [[0, 3], [8, 3]])
      fixture(fixed, [[0, 1], [8, 1]], indexed=True)
      self.payload = broken.read_bytes()
      self.files = {self.deliverable: [len(self.payload), 2, 2], self.scratch: [100, 2, 2]}
      self.reads, self.logs = [], []
      self.workdir = "/app"
      self.cancelled = asyncio.Event()
      check = completion_check.for_instruction(self.instruction)
      self.assertEqual(check.site_output, "submission/campus.ifc")
      self.assertEqual(check.required, [])
      before = {self.deliverable: [100, 1, 1]}

      feedback = await completion_check.review(self, check, before)
      self.assertIn("Road R1 overlaps building footprint B1", feedback)
      self.assertEqual(self.reads, [self.deliverable])

      self.payload = fixed.read_bytes()
      feedback = await completion_check.review(self, check, before)
      self.assertEqual(feedback, "")
      self.assertIn('"status": "passed"', self.logs[-1])

  async def test_scratch_does_not_satisfy_missing_deliverable(self):
    self.files, self.reads = {self.scratch: [100, 2, 2]}, []
    self.workdir = "/app"
    check = completion_check.for_instruction(self.instruction)
    feedback = await completion_check.review(self, check, {})
    self.assertIn("submission/campus.ifc is missing", feedback)
    self.assertEqual(self.reads, [])

  async def test_unavailable_read_is_logged(self):
    self.files = {self.deliverable: [100, 2, 2]}
    self.workdir = "/app"
    self.logs, self.reads = [], []
    self.payload = None
    check = completion_check.for_instruction(self.instruction)
    self.assertEqual(await completion_check.review(self, check, {}), "")
    self.assertIn('"status": "unavailable"', self.logs[-1])

  def test_mep_checks_keep_the_existing_class_selection(self):
    check = completion_check.for_instruction("Deliver an IFC4 model with IfcDuctSegment routing.")
    self.assertIsNone(check.site_output)
    self.assertEqual(check.required, [{"ifcClass": "IfcDuctSegment"}])

  async def exec(self, command, timeout_sec):
    return {"exit_code": 0, "output": json.dumps(self.files)}

  async def read_file(self, path):
    self.reads.append(path)
    if self.payload is None:
      raise taskbridge.TaskError("Synthetic read limit")
    return self.payload

  async def log(self, text):
    self.logs.append(text)


if __name__ == "__main__":
  unittest.main()
