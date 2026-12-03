"""Check road corridors against building footprints in an exported site IFC."""

import json
import math
import sys


# Ignore numerical residue at a boundary-only contact.
AREA_EPSILON_M2 = 1e-6


def road_corridors(networks, line_string):
  if not isinstance(networks, list) or any(not isinstance(item, dict) for item in networks):
    raise ValueError("DCD_Networks.networks must be a list of network objects.")

  roads = []
  for item in networks:
    if item.get("type") != "road":
      continue
    name = item.get("id")
    if not isinstance(name, str) or not name.strip():
      raise ValueError("A road in DCD_Networks has no ID.")
    width = item.get("width_m")
    if type(width) not in (int, float) or not math.isfinite(width) or width <= 0:
      raise ValueError(f"Road {name}: width_m must be a finite positive number.")
    points = item.get("geom")
    if not isinstance(points, list) or len(points) < 2 or any(
        not isinstance(point, list) or len(point) != 2 or any(
            type(value) not in (int, float) or not math.isfinite(value)
            for value in point
        )
        for point in points
    ):
      raise ValueError(f"Road {name}: geom must contain at least two finite XY points.")
    centerline = line_string(points)
    if centerline.length == 0:
      raise ValueError(f"Road {name}: the centerline has zero length.")
    # Flat caps keep the road within its stated endpoints.
    roads.append((name, centerline.buffer(width / 2, cap_style="flat")))
  if not roads:
    raise ValueError("DCD_Networks has no roads to check.")
  return roads


def footprint(building, settings, create_shape, polygon, union_all):
  body = [
      representation
      for representation in getattr(building.Representation, "Representations", ())
      if (representation.RepresentationIdentifier or "").lower() == "body"
  ]
  if len(body) != 1:
    raise ValueError("Expected one Body representation.")
  shape = create_shape(settings, building, body[0])
  vertices = shape.geometry.verts
  faces = shape.geometry.faces
  triangles = []
  for offset in range(0, len(faces), 3):
    points = [
        (vertices[index * 3], vertices[index * 3 + 1])
        for index in faces[offset:offset + 3]
    ]
    triangle = polygon(points)
    if triangle.area > 0:
      triangles.append(triangle)
  return union_all(triangles)


def inspect(path):
  try:
    import ifcopenshell
    from ifcopenshell.geom import create_shape, settings
    from ifcopenshell.util.element import get_pset
    from shapely import LineString, Polygon, union_all
    from shapely.errors import GEOSException
  except ImportError:
    return {"status": "unavailable", "reason": "Site IFC checking libraries are missing from the harness environment."}

  try:
    model = ifcopenshell.open(path)
    sites = model.by_type("IfcSite")
    if len(sites) != 1:
      raise ValueError("The site IFC needs one IfcSite for DCD_Networks.")
    payload = get_pset(sites[0], "DCD_Networks", "json", should_inherit=False)
    if not isinstance(payload, str):
      raise ValueError("Missing DCD_Networks.json on the IfcSite.")
    network_data = json.loads(payload)
    if not isinstance(network_data, dict):
      raise ValueError("DCD_Networks.json must contain a JSON object.")
    roads = road_corridors(network_data.get("networks"), LineString)

    geometry = settings()
    geometry.set("use-world-coords", True)
    geometry.set("convert-back-units", False)
    footprints = []
    for building in model.by_type("IfcBuilding"):
      name = get_pset(building, "DCD_Layout", "LayoutId", should_inherit=False)
      name = name or building.Name or building.GlobalId
      try:
        shape = footprint(building, geometry, create_shape, Polygon, union_all)
      except (AttributeError, IndexError, RuntimeError, TypeError, ValueError, GEOSException) as exc:
        raise ValueError(f"Building {name}: cannot extract its Body footprint.") from exc
      if shape.is_empty or not shape.is_valid or not math.isfinite(shape.area):
        raise ValueError(f"Building {name}: no valid footprint could be extracted.")
      footprints.append((name, shape))
    if not footprints:
      raise ValueError("No IfcBuilding footprints were found.")

    conflicts = []
    conflict_count = 0
    for road_id, corridor in roads:
      for building_id, building_shape in footprints:
        area = corridor.intersection(building_shape).area
        if area > AREA_EPSILON_M2:
          conflict_count += 1
          if len(conflicts) < 8:
            conflicts.append({
                "road": road_id,
                "building": building_id,
                "overlap_m2": round(area, 6),
            })
    return {
        "status": "failed" if conflict_count else "passed",
        "road_count": len(roads),
        "footprint_count": len(footprints),
        "conflict_count": conflict_count,
        "conflicts": conflicts,
    }
  except (OSError, RuntimeError, ValueError, OverflowError, GEOSException) as exc:
    return {"status": "failed", "reason": str(exc)[:500]}


if __name__ == "__main__":
  print(json.dumps(inspect(sys.argv[1]), allow_nan=False))
