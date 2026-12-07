"""Check task-specified IFC types and geometry without using benchmark graders."""

from importlib.util import find_spec
import json
import math
import sys


def inspect(path, required):
  try:
    import ifcopenshell
    import ifcopenshell.geom
    import ifcopenshell.validate
  except ImportError:
    return {"status": "unavailable", "reason": "IfcOpenShell is not installed in the task environment"}

  try:
    model = ifcopenshell.open(path)
  except (OSError, RuntimeError, ValueError, ifcopenshell.Error) as exc:
    return {"status": "failed", "reason": f"Cannot open IFC: {exc}"}

  logger = ifcopenshell.validate.json_logger()
  # IfcOpenShell's EXPRESS rule executor depends on pytest.
  express_rules = find_spec("_pytest") is not None
  ifcopenshell.validate.validate(model, logger, express_rules=express_rules)
  settings = ifcopenshell.geom.settings()
  classes = []
  for requirement in required:
    try:
      objects = model.by_type(requirement["ifcClass"])
    except RuntimeError:
      classes.append(dict(requirement, count=0, measurable=0, issue="Class absent from IFC schema"))
      continue
    if predefined := requirement.get("predefinedType"):
      objects = [element for element in objects if getattr(element, "PredefinedType", None) == predefined]
    measurable = sum(has_geometry(settings, element, ifcopenshell.geom) for element in objects)
    classes.append(dict(requirement, count=len(objects), measurable=measurable))

  failed = bool(logger.statements) or any(
      item["measurable"] == 0 or item["measurable"] != item["count"] for item in classes
  )
  return {
      "status": "failed" if failed else "passed",
      "schema": model.schema,
      "express_rules_checked": express_rules,
      "schema_violations": len(logger.statements),
      "examples": [
          str(item.get("message", ""))[:500] for item in logger.statements[:5]
      ],
      "classes": classes,
  }


def has_geometry(settings, element, geom):
  if not getattr(element, "Representation", None):
    return False
  try:
    shape = geom.create_shape(settings, element)
    vertices = shape.geometry.verts
  except (AttributeError, RuntimeError, TypeError, ValueError):
    return False
  if len(vertices) < 6 or not all(map(math.isfinite, vertices)):
    return False
  return any(max(vertices[axis::3]) > min(vertices[axis::3]) for axis in range(3))


if __name__ == "__main__":
  print(json.dumps(inspect(sys.argv[1], json.loads(sys.argv[2]))))
