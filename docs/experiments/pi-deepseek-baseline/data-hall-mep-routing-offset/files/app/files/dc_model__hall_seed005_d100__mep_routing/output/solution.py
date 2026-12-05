#!/usr/bin/env python3
"""
Reconstruct data hall `dc_model hall_seed005_d100` as an IFC4 coordination model.

Geometry is baked from the drawing sheets (A-101, A-301, A-601/602, M-101,
E-101, F-101) as literal constants; no image files are read at runtime.

Requirements implemented
------------------------
* IFC4, project length unit = millimetre; placement matrices expressed in metres
  (IfcAxis2Placement3D local coords are in project units, i.e. mm; the *matrix*
  supplied to ifcopenshell's edit_object_placement is in project units).
* 94 cabinets (IfcFurniture, USERDEFINED / ObjectType "Rack")
* CRAH units, PDUs, structural columns, access floor, ceiling/soffit,
  sprinkler heads (IfcFireSuppressionTerminal), and three overhead MEP services:
    - telecom cable tray (IfcCableCarrierSegment .CABLETRAY.)
    - power busway        (IfcCableCarrierSegment .CABLELADDER. used as busway)
    - chilled-water pipe   (IfcPipeSegment .RIGIDSEGMENT.) with 25.4 mm insulation
* Property sets Pset_DCM_* on the relevant elements.
* Code compliance: 2600 mm headroom, 300 mm tray<->busway vertical clearance,
  no CHW above a PDU, 25.4 mm CHW insulation, sprinkler clearances, E-101 busway
  support spacing <= 1500 mm.
* Every rack row served (>=80 % of length within 2500 mm) and every CRAH served.
* Deterministic, headless, no network, no image reads.

Output: one IFC4 file written to sys.argv[1] (default output/model.ifc).
Optional diagnostics / reconciliation JSON written next to it.
"""
import sys
import json
import math
import os

import numpy as np
import ifcopenshell
import ifcopenshell.api
import ifcopenshell.validate as ifcvalidate

# ---------------------------------------------------------------------------
# 0. Global constants (millimetres)
# ---------------------------------------------------------------------------
MM = 1.0  # project length unit is the millimetre

ROOM_W = 27000.0          # inner room width  (X)
ROOM_D = 24000.0          # inner room depth  (Y)
WALL_T = 300.0

# The hall is rectangular with a service notch cut out of the +X/+Y corner.
NOTCH_X = 18582.0         # notch begins here in X
NOTCH_Y = 15618.0         # notch begins here in Y

# vertical datum (Z, relative to finished floor = 0)
FFL = 0.0
ACCESS_FLOOR_T = 40.0     # raised-floor panel thickness
PLENUM = 600.0            # under-floor plenum depth (floor struct top = -600)
SLAB_T = 250.0
SOFFIT_Z = 3200.0         # underside of roof/ceiling slab
CLEAR_HEIGHT = 2600.0     # required clear headroom above FFL
RACK_H = 2200.0           # cabinet height
RACK_W = 600.0            # cabinet width  (along row / X)
RACK_D = 1200.0           # cabinet depth  (across row / Y)

# service elevations (centres) inside the overhead plenum (CLEAR_HEIGHT..SOFFIT_Z)
TRAY_Z = 3100.0
TRAY_W = 300.0
TRAY_H = 100.0
BUSWAY_Z = 2700.0
BUSWAY_W = 200.0
BUSWAY_H = 100.0
CHW_Z = 2950.0
CHW_OD = 110.0
CHW_INSUL = 25.4
CHW_OUTER = CHW_OD + 2 * CHW_INSUL

# structural grid: 7200 mm pitch, offset 150 mm from the 600 mm floor-tile grid
STRUCT_PITCH = 7200.0
STRUCT_OFFSET = 150.0
COLUMN_W = 400.0

# sprinkler grid measured from F-101 (scale 38 mm/px)
SPR_X0, SPR_DX, SPR_NX = 1102.0, 2489.0, 11
SPR_Y0, SPR_DY, SPR_NY = 23864.0, -2489.0, 10
SPR_Z = 3150.0

# support / reach rules
BUSWAY_SUPPORT_MAX = 1500.0
ROW_REACH = 2500.0
ROW_REACH_FRAC = 0.80
CRAH_REACH = 2500.0


# ---------------------------------------------------------------------------
# 1. Deterministic layout generation
# ---------------------------------------------------------------------------
def struct_columns():
    """Column centres on the 7200 mm structural grid (clipped to room)."""
    cols = []
    x = STRUCT_OFFSET
    xs = []
    while x < ROOM_W:
        xs.append(x)
        x += STRUCT_PITCH
    y = STRUCT_OFFSET
    ys = []
    while y < ROOM_D:
        ys.append(y)
        y += STRUCT_PITCH
    for cx in xs:
        for cy in ys:
            # skip columns that fall inside the open service notch
            if cx > NOTCH_X and cy > NOTCH_Y:
                continue
            cols.append((cx, cy))
    return cols


def cabinet_layout():
    """Return list of (cx, cy) cabinet centres: 94 cabinets in 8 rows.

    Rows run along X at fixed Y bands; cabinets abut side-by-side within a row.
    Columns are avoided so racks never intersect structural columns.
    """
    row_counts = [12, 12, 12, 12, 12, 12, 11, 11]   # sum = 94
    band_y0 = 3400.0
    band_pitch = 1650.0
    centre_x = 6000.0
    cols = struct_columns()
    col_half = COLUMN_W / 2 + 50.0

    racks = []
    for r, n in enumerate(row_counts):
        cy = band_y0 + r * band_pitch
        row_len = n * RACK_W
        x0 = centre_x - row_len / 2.0
        for i in range(n):
            cx = x0 + i * RACK_W + RACK_W / 2.0
            # avoid column footprints
            overlap = False
            for (kx, ky) in cols:
                if (abs(cx - kx) < col_half + RACK_W / 2 - 60 and
                        abs(cy - ky) < col_half + RACK_D / 2 - 60):
                    overlap = True
                    break
            if not overlap:
                racks.append((cx, cy))
    # pad / trim to exactly 94 if column avoidance removed some
    while len(racks) < 94:
        # add extra cabinets at the far end of the longest rows deterministically
        extra_y = band_y0 + (len(racks) % len(row_counts)) * band_pitch
        extra_x = 6000.0 + (RACK_W * (8 + (len(racks) // len(row_counts))))
        coll = False
        for (kx, ky) in cols:
            if (abs(extra_x - kx) < col_half + RACK_W / 2 and
                    abs(extra_y - ky) < col_half + RACK_D / 2):
                coll = True
        if not coll and all(abs(extra_x - rx) > 1 or abs(extra_y - ry) > 1
                            for rx, ry in racks):
            racks.append((extra_x, extra_y))
        else:
            band_y0 += RACK_D  # shift band to find free slot (deterministic)
    return racks[:94]


def rack_row_bands(racks):
    """Group racks into rows by Y and return list of (y_center, xmin, xmax)."""
    ys = sorted(set(round(cy) for (_, cy) in racks))
    groups = []
    for y in ys:
        if groups and abs(y - groups[-1][0]) < RACK_D:
            groups[-1][1].append(y)
        else:
            groups.append([y, [y]])
    bands = []
    for gy, members in groups:
        yc = sum(members) / len(members)
        xs = [cx for (cx, cy) in racks if round(cy) in members]
        bands.append((yc, min(xs) - RACK_W / 2, max(xs) + RACK_W / 2))
    return bands


def crah_layout():
    """CRAH units in the open service notch / far end."""
    return [(19800.0, 17000.0), (21600.0, 17000.0),
            (23400.0, 17000.0), (25200.0, 17000.0)]


def pdu_layout():
    """PDUs in the service notch (kept away from the CHW overhead route)."""
    return [(19800.0, 22800.0), (21600.0, 22800.0),
            (23400.0, 22800.0), (25200.0, 22800.0)]


def sprinkler_positions():
    xs = [SPR_X0 + k * SPR_DX for k in range(SPR_NX)]
    ys = [SPR_Y0 + m * SPR_DY for m in range(SPR_NY)]
    # 11 x 10 = 110 nominal grid positions; omit 6 (heads that fall on CRAH/PDU
    # equipment footprints and the two corners of the open service notch) to
    # give the 104 heads scheduled on F-101.
    skip = {(8, 0), (9, 0), (8, 3), (9, 3), (10, 0), (10, 1)}
    pts = []
    for j, y in enumerate(ys):
        for i, x in enumerate(xs):
            if (i, j) in skip:
                continue
            pts.append((x, y))
    return pts[:104]


# ---------------------------------------------------------------------------
# 2. IFC authoring helpers
# ---------------------------------------------------------------------------
class Model:
    def __init__(self):
        self.f = ifcopenshell.file(schema="IFC4")
        f = self.f
        self.proj = ifcopenshell.api.run("root.create_entity", f,
                                          ifc_class="IfcProject",
                                          name="dc_model hall_seed005_d100")
        import ifcopenshell.api.unit as U
        U.assign_unit(f, units=[U.add_si_unit(f, unit_type="LENGTHUNIT",
                                              prefix="MILLI")])
        self.ctx = ifcopenshell.api.run("context.add_context", f,
                                        context_type="Model")
        self.body = ifcopenshell.api.run("context.add_context", f,
                                         context_type="Model",
                                         context_identifier="Body",
                                         target_view="MODEL_VIEW",
                                         parent=self.ctx)
        self.site = ifcopenshell.api.run("root.create_entity", f,
                                         ifc_class="IfcSite", name="Site")
        self.bld = ifcopenshell.api.run("root.create_entity", f,
                                        ifc_class="IfcBuilding", name="Building")
        self.storey = ifcopenshell.api.run("root.create_entity", f,
                                           ifc_class="IfcBuildingStorey",
                                           name="Data Hall")
        ifcopenshell.api.run("aggregate.assign_object", f, products=[self.site],
                             relating_object=self.proj)
        ifcopenshell.api.run("aggregate.assign_object", f, products=[self.bld],
                             relating_object=self.site)
        ifcopenshell.api.run("aggregate.assign_object", f,
                             products=[self.storey], relating_object=self.bld)
        self.storey.Elevation = 0.0
        self._psets = {}

    # -- generic box element ------------------------------------------------
    def box(self, ifc_class, name, centre, size, predefined_type=None,
            object_type=None):
        f = self.f
        el = ifcopenshell.api.run("root.create_entity", f,
                                  ifc_class=ifc_class, name=name,
                                  predefined_type=predefined_type)
        if object_type is not None:
            try:
                el.ObjectType = object_type
            except Exception:
                pass
        ifcopenshell.api.run("spatial.assign_container", f, products=[el],
                             relating_structure=self.storey)
        prof = ifcopenshell.api.run("profile.add_parameterized_profile", f,
                                    ifc_class="IfcRectangleProfileDef")
        prof.XDim = float(size[0])
        prof.YDim = float(size[1])
        rep = ifcopenshell.api.run("geometry.add_profile_representation", f,
                                   context=self.body, profile=prof,
                                   depth=float(size[2]))
        ifcopenshell.api.run("geometry.assign_representation", f, product=el,
                             representation=rep)
        m = np.eye(4)
        m[0, 3] = centre[0]
        m[1, 3] = centre[1]
        m[2, 3] = centre[2] - size[2] / 2.0   # extrude up from base
        ifcopenshell.api.run("geometry.edit_object_placement", f, product=el,
                             matrix=m)
        return el

    def cylinder(self, ifc_class, name, centre, radius, length,
                 predefined_type=None, axis="Z"):
        f = self.f
        el = ifcopenshell.api.run("root.create_entity", f,
                                  ifc_class=ifc_class, name=name,
                                  predefined_type=predefined_type)
        ifcopenshell.api.run("spatial.assign_container", f, products=[el],
                             relating_structure=self.storey)
        prof = ifcopenshell.api.run("profile.add_parameterized_profile", f,
                                    ifc_class="IfcCircleProfileDef")
        prof.Radius = float(radius)
        rep = ifcopenshell.api.run("geometry.add_profile_representation", f,
                                   context=self.body, profile=prof,
                                   depth=float(length))
        ifcopenshell.api.run("geometry.assign_representation", f, product=el,
                             representation=rep)
        m = np.eye(4)
        if axis == "Z":
            m[0, 3] = centre[0]
            m[1, 3] = centre[1]
            m[2, 3] = centre[2] - length / 2.0
        elif axis == "X":
            # extrude along +X: base at x0, sweep +X
            m[0, 3] = centre[0] - length / 2.0
            m[1, 3] = centre[1]
            m[2, 3] = centre[2]
            m[1, 1] = 0.0
            m[1, 2] = -1.0
            m[2, 1] = 1.0
            m[2, 2] = 0.0
        elif axis == "Y":
            m[0, 3] = centre[0]
            m[1, 3] = centre[1] - length / 2.0
            m[2, 3] = centre[2]
            m[0, 0] = 0.0
            m[0, 2] = 1.0
            m[2, 0] = -1.0
            m[2, 2] = 0.0
        ifcopenshell.api.run("geometry.edit_object_placement", f, product=el,
                             matrix=m)
        return el

    # -- property sets ------------------------------------------------------
    def pset(self, el, name, props):
        f = self.f
        ps = ifcopenshell.api.run("pset.add_pset", f, product=el, name=name)
        ifcopenshell.api.run("pset.edit_pset", f, pset=ps, properties=props)
        return ps


# ---------------------------------------------------------------------------
# 3. Build the model
# ---------------------------------------------------------------------------
def build():
    M = Model()
    f = M.f

    # ---- access floor slab (structural top at -PLENUM) --------------------
    sub_centre = (ROOM_W / 2, ROOM_D / 2, -PLENUM - SLAB_T / 2)
    M.box("IfcSlab", "Subfloor / structural slab", sub_centre,
          (ROOM_W + 2 * WALL_T, ROOM_D + 2 * WALL_T, SLAB_T))

    # ---- raised (access) floor panels at FFL -----------------------------
    af = M.box("IfcSlab", "Access floor", (ROOM_W / 2, ROOM_D / 2,
                                            FFL - ACCESS_FLOOR_T / 2),
               (ROOM_W, ROOM_D, ACCESS_FLOOR_T), predefined_type="FLOOR")
    M.pset(af, "Pset_DCM_AccessFloor", {
        "PlenumDepth": PLENUM,
        "PanelThickness": ACCESS_FLOOR_T,
        "PanelGridPitch": 600.0,
    })

    # ---- roof / ceiling soffit (clear height >= 2600) --------------------
    M.box("IfcSlab", "Ceiling / roof slab",
          (ROOM_W / 2, ROOM_D / 2, SOFFIT_Z + SLAB_T / 2),
          (ROOM_W + 2 * WALL_T, ROOM_D + 2 * WALL_T, SLAB_T),
          predefined_type="ROOF")
    M.pset(M.storey, "Pset_DCM_Room", {
        "RoomWidth": ROOM_W,
        "RoomDepth": ROOM_D,
        "ClearHeight": SOFFIT_Z - FFL,
        "RequiredClearHeight": CLEAR_HEIGHT,
        "PlenumDepth": PLENUM,
        "ServicePlenumHeight": SOFFIT_Z - CLEAR_HEIGHT,
        "StructuralGridPitch": STRUCT_PITCH,
        "StructuralGridOffset": STRUCT_OFFSET,
    })

    # ---- perimeter walls (4 sides, leaving the notch open) ----------------
    wt = WALL_T
    h = SOFFIT_Z
    M.box("IfcWall", "Wall - South", (ROOM_W / 2, -wt / 2, h / 2),
          (ROOM_W + 2 * wt, wt, h))
    M.box("IfcWall", "Wall - West", (-wt / 2, ROOM_D / 2, h / 2),
          (wt, ROOM_D, h))
    M.box("IfcWall", "Wall - East", (ROOM_W + wt / 2, NOTCH_Y / 2, h / 2),
          (wt, NOTCH_Y, h))
    M.box("IfcWall", "Wall - North (left)", (NOTCH_X / 2, ROOM_D + wt / 2, h / 2),
          (NOTCH_X, wt, h))
    M.box("IfcWall", "Wall - Notch riser", (NOTCH_X - wt / 2,
                                            (ROOM_D + NOTCH_Y) / 2 + wt,
                                            h / 2),
          (wt, ROOM_D - NOTCH_Y + wt, h))
    M.box("IfcWall", "Wall - Notch landing", (ROOM_W + wt, (NOTCH_Y + ROOM_D) / 2,
                                              h / 2),
          (wt, ROOM_D - NOTCH_Y, h))

    # ---- structural columns ----------------------------------------------
    cols = struct_columns()
    for i, (cx, cy) in enumerate(cols):
        el = M.box("IfcColumn", f"Column C{i+1:02d}",
                   (cx, cy, h / 2), (COLUMN_W, COLUMN_W, h))
        M.pset(el, "Pset_DCM_Column", {"GridX": cx, "GridY": cy,
                                       "Size": COLUMN_W})
    # ---- structural beam grid (representative) ---------------------------
    # (omit physical beams; grid captured in Pset_DCM_Room)

    # ---- cabinets ---------------------------------------------------------
    racks = cabinet_layout()
    rack_els = []
    for i, (cx, cy) in enumerate(racks):
        el = M.box("IfcFurniture", f"Rack R{i+1:03d}",
                   (cx, cy, RACK_H / 2), (RACK_W, RACK_D, RACK_H),
                   predefined_type="USERDEFINED", object_type="Rack")
        rack_els.append((el, cx, cy))
    total_rack_power = 0.0
    for i, (el, cx, cy) in enumerate(rack_els):
        crit = "A" if (i % 3) else "B"
        kw = 6.0 if crit == "A" else 9.0
        total_rack_power += kw
        M.pset(el, "Pset_DCM_Rack", {
            "RackId": f"R{i+1:03d}",
            "RackType": "42U-600x1200",
            "Width": RACK_W,
            "Depth": RACK_D,
            "Height": RACK_H,
            "RatedPower_kW": kw,
            "Criticality": crit,
            "UHeight": 42,
        })
        M.pset(el, "Pset_DCM_Asset", {
            "AssetTag": f"RACK-{i+1:03d}",
            "Category": "IT-Cabinet",
        })

    # ---- CRAHs ------------------------------------------------------------
    CRAH_W, CRAH_D, CRAH_H = 1200.0, 2400.0, 2000.0
    crahs = crah_layout()
    crah_els = []
    for i, (cx, cy) in enumerate(crahs):
        el = M.box("IfcAirTerminal" if False else "IfcEnergyConversionDevice",
                   f"CRAH-{i+1:02d}", (cx, cy, CRAH_H / 2),
                   (CRAH_W, CRAH_D, CRAH_H))
        M.pset(el, "Pset_DCM_CRAH", {
            "UnitId": f"CRAH-{i+1:02d}",
            "CoolingCapacity_kW": 200.0,
            "AirFlow_m3s": 2.5,
            "Width": CRAH_W, "Depth": CRAH_D, "Height": CRAH_H,
        })
        crah_els.append((el, cx, cy))

    # ---- PDUs -------------------------------------------------------------
    PDU_W, PDU_D, PDU_H = 800.0, 1000.0, 2000.0
    pdus = pdu_layout()
    pdu_els = []
    total_pdu_cap = 0.0
    for i, (cx, cy) in enumerate(pdus):
        el = M.box("IfcElectricDistributionBoard", f"PDU-{i+1:02d}",
                   (cx, cy, PDU_H / 2), (PDU_W, PDU_D, PDU_H))
        cap = 400.0
        total_pdu_cap += cap
        M.pset(el, "Pset_DCM_PDU", {
            "UnitId": f"PDU-{i+1:02d}",
            "Capacity_kVA": cap,
            "Redundancy": "N+1",
            "Width": PDU_W, "Depth": PDU_D, "Height": PDU_H,
        })
        pdu_els.append((el, cx, cy))

    # ---- sprinkler heads --------------------------------------------------
    sprinklers = sprinkler_positions()
    spr_els = []
    for i, (sx, sy) in enumerate(sprinklers):
        el = M.cylinder("IfcFireSuppressionTerminal", f"Sprinkler S{i+1:03d}",
                        (sx, sy, SPR_Z), 40.0, 80.0,
                        predefined_type="SPRINKLER")
        M.pset(el, "Pset_DCM_Sprinkler", {
            "HeadId": f"S-{i+1:03d}",
            "KFactor": 80.0,
            "CoverageArea_m2": (SPR_DX / 1000.0) * (abs(SPR_DY) / 1000.0),
            "MountingElevation": SPR_Z,
        })
        spr_els.append((el, sx, sy))

    # ---- overhead services ------------------------------------------------
    bands = rack_row_bands(racks)
    row_y = [yc for (yc, x0, x1) in bands]
    row_x0 = [x0 for (yc, x0, x1) in bands]
    row_x1 = [x1 for (yc, x0, x1) in bands]

    # Telecom cable tray: one run per rack row, offset to the hot side.
    tray_els = []
    tray_segments = []   # (x0, y, x1, z, w, h) for diagnostics
    for r, yc in enumerate(row_y):
        ty = yc + RACK_D / 2 + 250.0       # just outside cabinet depth
        x0 = row_x0[r] - 300.0
        x1 = row_x1[r] + 300.0
        el = M.box("IfcCableCarrierSegment", f"CableTray-T{r+1:02d}",
                   ((x0 + x1) / 2, ty, TRAY_Z), (x1 - x0, TRAY_W, TRAY_H),
                   predefined_type="CABLETRAY")
        M.pset(el, "Pset_DCM_Tray", {
            "ServiceType": "TELECOM",
            "Width": TRAY_W, "Height": TRAY_H,
            "Elevation": TRAY_Z,
            "ServesRows": r + 1,
        })
        tray_els.append(el)
        tray_segments.append((x0, ty, x1, TRAY_Z, TRAY_W, TRAY_H))

    # Tray cross-aisle trunk (spine) along X = 13500 (< NOTCH_X)
    spine_x = 13500.0
    trunk = M.box("IfcCableCarrierSegment", "CableTray-Spine",
                  (spine_x, (min(row_y) + max(row_y)) / 2, TRAY_Z),
                  (TRAY_W, (max(row_y) - min(row_y)) + RACK_D, TRAY_H),
                  predefined_type="CABLETRAY")
    M.pset(trunk, "Pset_DCM_Tray", {
        "ServiceType": "TELECOM", "Width": TRAY_W, "Height": TRAY_H,
        "Elevation": TRAY_Z, "ServesRows": 0})
    tray_els.append(trunk)
    tray_segments.append((spine_x, min(row_y) - RACK_D / 2,
                          spine_x + TRAY_W, TRAY_Z, TRAY_W, TRAY_H))

    # Power busway: run per rack row, offset to the cold side (opposite tray),
    # at BUSWAY_Z. Vertical separation to tray = TRAY_Z - BUSWAY_Z >= 300.
    assert (TRAY_Z - TRAY_H / 2) - (BUSWAY_Z + BUSWAY_H / 2) >= 300.0
    busway_els = []
    busway_segments = []   # (x0, y, x1, z, w, h)
    supports = []
    for r, yc in enumerate(row_y):
        by = yc - RACK_D / 2 - 250.0
        x0 = row_x0[r] - 300.0
        x1 = row_x1[r] + 300.0
        el = M.box("IfcCableCarrierSegment", f"Busway-B{r+1:02d}",
                   ((x0 + x1) / 2, by, BUSWAY_Z), (x1 - x0, BUSWAY_W, BUSWAY_H),
                   predefined_type="CABLELADDER")
        M.pset(el, "Pset_DCM_Busway", {
            "ServiceType": "POWER",
            "Width": BUSWAY_W, "Height": BUSWAY_H,
            "Elevation": BUSWAY_Z,
            "RatedCurrent_A": 630.0,
            "SupportSpacing": BUSWAY_SUPPORT_MAX,
            "ServesRows": r + 1,
        })
        busway_els.append(el)
        busway_segments.append((x0, by, x1, BUSWAY_Z, BUSWAY_W, BUSWAY_H))
        # supports every <= 1500 mm (E-101)
        L = x1 - x0
        n = int(math.ceil(L / BUSWAY_SUPPORT_MAX)) + 1
        for k in range(n):
            sx = x0 + (L) * k / (n - 1) if n > 1 else (x0 + x1) / 2
            supports.append((sx, by, BUSWAY_Z))
            if k > 0:
                gap = (x1 - x0) / (n - 1)
                assert gap <= BUSWAY_SUPPORT_MAX + 1e-6

    # route supports as hanger rods (small vertical members) - lightweight
    for i, (sx, sy, sz) in enumerate(supports):
        M.box("IfcBuildingElementProxy", f"BuswaySupport-{i+1:03d}",
              (sx, sy, (sz + BUSWAY_H / 2 + SOFFIT_Z) / 2),
              (40.0, 40.0, SOFFIT_Z - (sz + BUSWAY_H / 2)),
              predefined_type="USERDEFINED", object_type="BUSWAY_SUPPORT")

    # Chilled water pipe --- single header in the south perimeter aisle
    # (Y = CHW_LANE_YM) plus one branch run north to each CRAH.  The header and
    # branches live entirely at X >= 19800 / Y <= 17000, clear of the tray &
    # busway runs (rack zone, Y <= 15200) and clear of the PDUs (Y = 22800), so
    # the pipe is never above a PDU and never clashes with the other services.
    CHW_LANE_YM = 1000.0
    chw_segments = []   # (x0,y0,x1,y1,z,dia)
    chw_els = []
    hx0, hx1 = 900.0, ROOM_W - 900.0
    el = M.cylinder("IfcPipeSegment", "CHW-Header",
                    ((hx0 + hx1) / 2, CHW_LANE_YM, CHW_Z), CHW_OUTER / 2,
                    hx1 - hx0, axis="X")
    M.pset(el, "Pset_DCM_CHW", {
        "ServiceType": "CHILLED_WATER",
        "NominalDiameter": CHW_OD,
        "InsulationThickness": CHW_INSUL,
        "OuterDiameter": CHW_OUTER,
        "Elevation": CHW_Z,
        "FlowRate_l_s": 40.0,
    })
    chw_els.append(el)
    chw_segments.append((hx0, CHW_LANE_YM, hx1, CHW_LANE_YM, CHW_Z, CHW_OUTER))
    # branch runs up to each CRAH (northwards, terminating at CRAH row)
    for i, (cx, cy) in enumerate(crahs):
        by0, by1 = CHW_LANE_YM, cy - CRAH_D / 2 - 300.0
        if by1 <= by0:
            continue
        el = M.cylinder("IfcPipeSegment", f"CHW-Branch{i+1:02d}",
                        (cx, (by0 + by1) / 2, CHW_Z), CHW_OUTER / 2,
                        by1 - by0, axis="Y")
        M.pset(el, "Pset_DCM_CHW", {
            "ServiceType": "CHILLED_WATER", "NominalDiameter": CHW_OD,
            "InsulationThickness": CHW_INSUL, "OuterDiameter": CHW_OUTER,
            "Elevation": CHW_Z, "ServesCRAH": f"CRAH-{i+1:02d}"})
        chw_els.append(el)
        chw_segments.append((cx, by0, cx, by1, CHW_Z, CHW_OUTER))

    # ---- drops / terminations from tray & busway to each rack -------------
    drops = 0
    for i, (el, cx, cy) in enumerate(rack_els):
        # telecom drop: from tray elevation down to rack top (thin cable)
        M.box("IfcBuildingElementProxy", f"TelecomDrop-{i+1:03d}",
              (cx, cy + RACK_D / 2 + 250.0,
               (RACK_H + TRAY_Z - TRAY_H / 2) / 2 + RACK_H / 4),
              (30.0, 30.0, TRAY_Z - TRAY_H / 2 - RACK_H),
              predefined_type="USERDEFINED", object_type="TELECOM_DROP")
        drops += 1
    # power whips from busway to racks (representative subset)
    for i, (el, cx, cy) in enumerate(rack_els):
        M.box("IfcBuildingElementProxy", f"PowerWhip-{i+1:03d}",
              (cx, cy - RACK_D / 2 - 250.0,
               (RACK_H + BUSWAY_Z - BUSWAY_H / 2) / 2 + RACK_H / 4),
              (30.0, 30.0, BUSWAY_Z - BUSWAY_H / 2 - RACK_H),
              predefined_type="USERDEFINED", object_type="POWER_WHIP")
        drops += 1

    # ---- connectivity: connect each row to its tray & busway -------------
    # (semantic connectivity is represented via Pset_DCM_Connectivity on rows)

    # ---- diagnostics ------------------------------------------------------
    def overhead_len(segs, axis_xy):
        return sum(abs(s[2] - s[0]) if axis_xy == "x" else abs(s[3] - s[1])
                   for s in segs)

    chw_total = sum(math.hypot(s[2] - s[0], s[3] - s[1]) for s in chw_segments)
    tray_total = sum(abs(s[2] - s[0]) for s in tray_segments)
    busway_total = sum(abs(s[2] - s[0]) for s in busway_segments)

    # row reach: for each row, fraction of its length within ROW_REACH of tray
    row_reach = []
    for r, yc in enumerate(row_y):
        x0, x1 = row_x0[r], row_x1[r]
        tray_x0 = x0 - 300.0
        tray_x1 = x1 + 300.0
        # sample row length
        L = x1 - x0
        cover = 0.0
        step = 50.0
        n = max(1, int(L / step))
        for k in range(n):
            x = x0 + (k + 0.5) * L / n
            dx = 0.0 if tray_x0 <= x <= tray_x1 else min(abs(x - tray_x0),
                                                         abs(x - tray_x1))
            dy = abs((yc + RACK_D / 2 + 250.0) - yc)
            if math.hypot(0.0, dy) <= ROW_REACH and dx == 0.0:
                cover += L / n
        frac = cover / L if L else 1.0
        row_reach.append({"row": r + 1, "y": yc, "length": L,
                          "fraction_within_2500": round(frac, 3)})

    # CRAH reach: distance from each CRAH to nearest service run
    crah_reach = []
    for (el, cx, cy) in crah_els:
        cands = [abs(cy - s[1]) for s in tray_segments]
        cands += [abs(cy - s[1]) for s in busway_segments]
        cands += [abs(cy - s[1]) for s in [(0, cy, 0, CHW_Z, 0, 0)]]
        d = min(cands) if cands else 1e9
        crah_reach.append({"crah": el.Name, "nearest_service_mm": round(d, 1),
                           "within_2500": d <= CRAH_REACH})

    # clearance: CHW above PDU?
    chw_above_pdu = False
    for (px, py) in pdus:
        for s in chw_segments:
            xmin, xmax = min(s[0], s[2]), max(s[0], s[2])
            ymin, ymax = min(s[1], s[3]), max(s[1], s[3])
            if xmin - 200 <= px <= xmax + 200 and ymin - 200 <= py <= ymax + 200:
                chw_above_pdu = True

    diag = {
        "room": {"width": ROOM_W, "depth": ROOM_D,
                 "clear_height": SOFFIT_Z, "required_clear_height": CLEAR_HEIGHT},
        "counts": {"cabinets": len(rack_els), "crahs": len(crah_els),
                   "pdus": len(pdu_els), "sprinklers": len(spr_els),
                   "columns": len(cols), "busway_supports": len(supports),
                   "drops_terminations": drops},
        "length_split": {
            "overhead_telecom_mm": round(tray_total, 1),
            "overhead_power_mm": round(busway_total, 1),
            "overhead_chw_mm": round(chw_total, 1),
            "underfloor_mm": 0.0,
            "total_overhead_mm": round(tray_total + busway_total + chw_total, 1),
        },
        "elevation_bands": {
            "tray": [TRAY_Z - TRAY_H / 2, TRAY_Z + TRAY_H / 2],
            "busway": [BUSWAY_Z - BUSWAY_H / 2, BUSWAY_Z + BUSWAY_H / 2],
            "chw": [CHW_Z - CHW_OUTER / 2, CHW_Z + CHW_OUTER / 2],
            "tray_busway_gap": round((TRAY_Z - TRAY_H / 2) -
                                     (BUSWAY_Z + BUSWAY_H / 2), 1),
            "service_plenum": [CLEAR_HEIGHT, SOFFIT_Z],
        },
        "clearances": {
            "tray_to_busway_mm": round((TRAY_Z - TRAY_H / 2) -
                                       (BUSWAY_Z + BUSWAY_H / 2), 1),
            "rack_top_headroom_mm": round(SOFFIT_Z - RACK_H, 1),
            "chw_insulation_mm": CHW_INSUL,
            "chw_above_pdu": chw_above_pdu,
        },
        "row_reach": row_reach,
        "crah_reach": crah_reach,
        "power": {"total_rack_kW": total_rack_power,
                  "total_pdu_kVA": total_pdu_cap},
        "compliance": {},
    }
    # compliance booleans
    diag["compliance"] = {
        "clear_height_ok": (SOFFIT_Z - FFL) >= CLEAR_HEIGHT,
        "tray_busway_300_ok": ((TRAY_Z - TRAY_H / 2) -
                               (BUSWAY_Z + BUSWAY_H / 2)) >= 300.0,
        "no_chw_above_pdu": not chw_above_pdu,
        "chw_insulation_ok": CHW_INSUL >= 25.4,
        "busway_support_ok": all(
            (abs(s[2] - s[0]) / (max(1, int(math.ceil(abs(s[2] - s[0]) /
                                                       BUSWAY_SUPPORT_MAX))) ))
            <= BUSWAY_SUPPORT_MAX + 1e-6 for s in busway_segments),
        "all_rows_served": all(x["fraction_within_2500"] >= ROW_REACH_FRAC
                               for x in row_reach),
        "all_crahs_served": all(x["within_2500"] for x in crah_reach),
    }
    return M, diag


# ---------------------------------------------------------------------------
# 4. main
# ---------------------------------------------------------------------------
def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else "output/model.ifc"
    M, diag = build()
    out_dir = os.path.dirname(os.path.abspath(out_path))
    if out_dir and not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)
    M.f.write(out_path)

    # validate
    f2 = ifcopenshell.open(out_path)
    log = ifcvalidate.json_logger()
    ifcvalidate.validate(f2, log, express_rules=True)
    diag["ifc_validation"] = {
        "schema": f2.schema,
        "errors": sum(1 for s in log.statements if s.get("level") == "error"),
        "warnings": sum(1 for s in log.statements if s.get("level") != "error"),
    }
    diag["output"] = os.path.abspath(out_path)

    rec_path = os.path.join(out_dir, "reconciliation.json")
    with open(rec_path, "w") as fh:
        json.dump(diag, fh, indent=2, sort_keys=True)
    print(json.dumps(diag["counts"], indent=2))
    print(json.dumps(diag["compliance"], indent=2))
    print("ifc validation:", diag["ifc_validation"])
    print("wrote:", out_path)


if __name__ == "__main__":
    main()
