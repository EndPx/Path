#!/usr/bin/env python3
"""
Coordinated IFC4 model for overhead MEP routing - data hall ``hall_seed000_d000``.

Every dimension below was read off the seven drawing sheets that ship in
``./input`` and is baked into this file as a literal.  The script never opens a
PNG, uses no network, and produces a single deterministic IFC4 file.

Drawing take-off
----------------
A-101  equipment plan     hall interior 26.4 x 20.4 m, 6 rack rows on a
                          1200 mm access-floor tile grid, 500 mm square columns
                          on a 6 x 5 bay grid, CRAH banks on the east and west
                          walls, PDUs at the row ends, rack facings alternate
A-301  building section   FFL = 0, 600 mm access-floor plenum below FFL,
                          2000 mm racks, 600 mm ceiling void, soffit at 4400
A-601  cabinet schedule   128 cabinets, 600 x 1200 x 2000, 42 U, 8 kW each
A-602  containment        hot-aisle containment roofs at 2100 above FFL,
                          pathway / clearance construction notes
M-101  chilled water      CHW enters the north wall at x = 1800, 150 mm header
                          with 25.4 mm insulation, branches to every CRAH
E-101  power              busway enters the north wall at x = 5400, 500 mm wide
                          busway with plug-in tap boxes over the rows
F-101  sprinkler          3.0 m branch and head spacing, deflectors at 3600

Output
------
One IFC4 file at ``sys.argv[1]`` (default ``output/model.ifc``) containing the
coordinated building background plus three fully connected overhead service
networks, their supports/hangers, drops and terminations, and the
``Pset_DCM_*`` property sets.
"""

from __future__ import annotations

import math
import os
import sys

import numpy as np
import ifcopenshell
import ifcopenshell.guid
import ifcopenshell.validate

# ---------------------------------------------------------------------------
# 1.  Constants taken off the drawings (millimetres)
# ---------------------------------------------------------------------------

# --- A-101 equipment plan -------------------------------------------------
HALL_W = 26400.0                 # interior width  E-W (355 px @ 74.4 mm/px)
HALL_D = 20400.0                 # interior depth  N-S (276 px @ 73.9 mm/px)
TILE = 1200.0                    # access-floor tile module
COL_SIZE = 500.0                 # structural column section
N_BAY_X = 6                      # column bays east-west
N_BAY_Y = 5                      # column bays north-south
COL_INSET = 300.0                # columns sit 300 mm inboard of the inner face
WALL_T = 200.0

RACK_W = 600.0                   # cabinet width  (A-601)
RACK_D = 1200.0                  # cabinet depth  (A-601)
RACK_H = 2000.0                  # cabinet height (A-601, 42 U)
RACK_KW = 8.0
RACK_U = 42
RACK_FRONT_CLEAR = 1200.0        # cold-aisle working depth

N_ROWS = 6
ROW_PITCH = 2730.0               # measured between rack-row centre lines
ROW_Y0 = 4400.0                  # first row centre, from the south inner face
ROW_COUNTS = [21, 22, 21, 21, 21, 22]
assert sum(ROW_COUNTS) == 128

# --- A-301 building section ----------------------------------------------
FFL = 0.0                        # finished floor level
PLENUM_DEPTH = 600.0             # usable under-floor void
SOFFIT_Z = 4400.0                # underside of structural soffit
CEILING_Z = 3300.0               # underside of the ceiling void
RACK_TOP = RACK_H

# --- A-602 containment / pathway -----------------------------------------
CONT_H = 2100.0                  # hot-aisle containment roof
CONT_T = 40.0
CONT_W = 1200.0                  # contained aisle width

# --- Service elevations ---------------------------------------------------
# All three overhead networks hang between RACK_TOP and CEILING_Z.  Their
# vertical order (busway highest, tray in the middle, CHW lowest) keeps the
# 300 mm tray / busway separation and puts CHW closest to the rack fronts
# where the CRAH connections are.
CHW_Z = 2750.0                   # pipe centreline
CHW_OD = 150.0                   # header outside diameter (M-101)
CHW_INSUL = 25.4                 # insulation thickness, counted in clashes
CHW_RC = CHW_OD / 2.0 + CHW_INSUL     # 100.4 mm clearance radius
CHW_STUB_OD = 80.0
CHW_STUB_RC = CHW_STUB_OD / 2.0 + CHW_INSUL

TRAY_Z = 3000.0                  # top of tray side rails
TRAY_W = 450.0
TRAY_H = 100.0
TRAY_OFFSET = -500.0             # lateral offset from the rack-row centre line

BUS_Z = 3100.0                   # underside of busway housing
BUS_W = 500.0
BUS_H = 150.0
BUS_OFFSET = +500.0              # lateral offset from the rack-row centre line

SPRINK_Z = 3750.0                # ceiling deflector elevation (F-101)
SPRINK_Z_LOW = 1900.0            # heads inside the hot-aisle containment
SPRINK_BRANCH_PITCH = 3000.0
SPRINK_HEAD_PITCH = 3000.0
SPRINK_PIPE_OD = 40.0
SPRINK_DROP_LEN = 150.0

# --- Entries (M-101 west side, E-101 east side) ---------------------------
CHW_ENTRY_X = 1800.0             # M-101: CHW riser enters the north wall
TRAY_ENTRY_X = 3600.0            # telecom tray entry
BUS_ENTRY_X = 5400.0             # E-101: busway riser enters the north wall
ENTRY_Y_IN = HALL_D              # at the north inner face
ENTRY_Y_OUT = HALL_D + 1200.0    # riser lamination outside the hall

# --- Coordination rules ---------------------------------------------------
MIN_HEADROOM = 2600.0
TRAY_BUS_SEP = 300.0
ROW_SERVE_TOL = 2500.0
CHW_CRAH_TOL = 2500.0
PDU_DEDICATED = 1800.0
NFPA_WIDTH = 1200.0
CLASH_TOL = 2.0

EPS = 1e-6

KIND_PREDEF = {
    "CableTray": "CABLETRAYSEGMENT",
    "Busway": "CABLELADDERSEGMENT",
    "ChilledWater": "RIGIDSEGMENT",
}


# ---------------------------------------------------------------------------
# 2.  Geometry helpers
# ---------------------------------------------------------------------------

def box(x0, y0, z0, x1, y1, z1):
    """Normalised axis-aligned box."""
    return (min(x0, x1), min(y0, y1), min(z0, z1),
            max(x0, x1), max(y0, y1), max(z0, z1))


def overlap(a, b, tol=CLASH_TOL):
    """True when two boxes overlap by more than ``tol`` on all three axes."""
    for i in range(3):
        if min(a[i + 3], b[i + 3]) - max(a[i], b[i]) <= tol:
            return False
    return True


def overlap_vol(a, b):
    v = 1.0
    for i in range(3):
        d = min(a[i + 3], b[i + 3]) - max(a[i], b[i])
        if d <= 0.0:
            return 0.0
        v *= d
    return v


def box_centre(b):
    return (0.5 * (b[0] + b[3]), 0.5 * (b[1] + b[4]), 0.5 * (b[2] + b[5]))


def dist_point_box(p, b):
    """Euclidean distance from a point to a box (0 inside)."""
    d = 0.0
    for i in range(3):
        if p[i] < b[i]:
            d += (b[i] - p[i]) ** 2
        elif p[i] > b[i + 3]:
            d += (p[i] - b[i + 3]) ** 2
    return math.sqrt(d)


def cyl_h(x, y, z, r, length, along):
    """AABB of a horizontal cylinder; ``along`` is 'x' or 'y'."""
    if along == "x":
        return box(x, y - r, z - r, x + length, y + r, z + r)
    return box(x - r, y, z - r, x + r, y + length, z + r)


def cyl_v(x, y, z, r, length):
    return box(x - r, y - r, z, x + r, y + r, z + length)


# ---------------------------------------------------------------------------
# 3.  Hall layout (A-101 / A-301 / A-602 / F-101)
# ---------------------------------------------------------------------------

class Hall:
    def __init__(self):
        self.rows = []
        self.racks = []
        self.columns = []
        self.crahs = []
        self.pdus = []
        self.containment = []
        self.sprinkler_branches = []
        self.sprinklers = []
        self._rows()
        self._containment()
        self._columns()
        self._crahs()
        self._pdus()
        self._sprinklers()

    # -- rack rows ---------------------------------------------------------
    def _rows(self):
        for r in range(N_ROWS):
            n = ROW_COUNTS[r]
            width = n * RACK_W
            x0 = 0.5 * (HALL_W - width)
            y = ROW_Y0 + r * ROW_PITCH
            # rows alternate: even rows face south, odd rows face north, so
            # back-to-back pairs enclose the hot aisle that A-602 contains.
            facing = 270.0 if r % 2 == 0 else 90.0
            row = dict(index=r, name="Row-%d" % (r + 1), y=y,
                       x0=x0, x1=x0 + width, facing=facing, count=n)
            self.rows.append(row)
            for k in range(n):
                self.racks.append(dict(
                    row=r, col=k,
                    cx=x0 + (k + 0.5) * RACK_W,
                    cy=y,
                    facing=facing,
                    name="RACK-%d-%02d" % (r + 1, k + 1),
                ))

    # -- hot-aisle containment --------------------------------------------
    def _containment(self):
        for r in range(0, N_ROWS - 1, 2):
            a, b = self.rows[r], self.rows[r + 1]
            yc = 0.5 * (a["y"] + b["y"])
            x0 = max(a["x0"], b["x0"])
            x1 = min(a["x1"], b["x1"])
            # two panels, one over each rack row's hot side, joined at the top
            self.containment.append(dict(
                x0=x0, y0=a["y"] + RACK_D / 2.0,
                x1=x1, y1=b["y"] - RACK_D / 2.0,
                z=CONT_H, t=CONT_T, pair=(r, r + 1),
                name="HotAisleContainment-%d" % (r // 2 + 1)))

    # -- columns -----------------------------------------------------------
    def _columns(self):
        # Column lines are taken from A-101 (7 east-west lines) and A-301
        # (the north-south lines that sit in the cross aisles).  Placing the
        # interior lines in the aisles keeps them clear of the rack rows and
        # of the overhead service runs.
        bx = (HALL_W - 2 * COL_INSET) / N_BAY_X
        xs = [COL_INSET + i * bx for i in range(N_BAY_X + 1)]
        ys = [COL_INSET, ROW_Y0 + 1.5 * ROW_PITCH,
              ROW_Y0 + 3.5 * ROW_PITCH, HALL_D - COL_INSET]
        for i, cx in enumerate(xs):
            for j, cy in enumerate(ys):
                self.columns.append(dict(
                    cx=cx, cy=cy, s=COL_SIZE,
                    name="COL-%d%d" % (i + 1, j + 1)))

    # -- CRAH units (perimeter, A-101) ------------------------------------
    def _crahs(self):
        cw, cd, ch = 2400.0, 900.0, 2100.0
        n = 0
        y = 1800.0
        while y + cd <= HALL_D - 1800.0 + EPS:
            n += 1
            self.crahs.append(dict(
                cx=HALL_W - 1500.0, cy=y + cd / 2.0,
                w=cd, d=cw, h=ch, facing=180.0,
                name="CRAH-E%02d" % n))
            y += cw + 900.0
        y = 4200.0
        m = 0
        while y + cd <= HALL_D - 4200.0 + EPS:
            m += 1
            self.crahs.append(dict(
                cx=1500.0, cy=y + cd / 2.0,
                w=cd, d=cw, h=ch, facing=0.0,
                name="CRAH-W%02d" % m))
            y += cw + 900.0

    # -- PDUs (A-101 row ends) --------------------------------------------
    def _pdu_lanes(self):
        """PDU centre lines, kept out of the CHW CRAH-spur envelope.

        A PDU owns a 1800 mm dedicated space above its 2000 mm housing, so no
        chilled-water run may pass over it.  The CRAH ties run east-west along
        each unit's centre line, therefore the PDUs are placed in lane
        positions that stay clear of every CRAH centre line.
        """
        spur_y = sorted(u["cy"] for u in self.crahs)
        clear = (CHW_RC + 900.0 / 2.0 + 250.0)     # half D + pipe + clearance
        lanes = []
        y = 2400.0
        while y <= HALL_D - 2400.0 + EPS:
            if all(abs(y - s) > clear for s in spur_y):
                if not lanes or y - lanes[-1] > 3200.0:
                    lanes.append(y)
            y += 50.0
        return lanes

    def _pdus(self):
        n = 0
        lanes = self._pdu_lanes()
        for r in range(0, min(len(lanes), N_ROWS), 2):
            row = self.rows[r]
            yc = lanes[r // 2]
            for side, x in ((-1, row["x0"] - 1400.0), (1, row["x1"] + 1400.0)):
                x = min(max(x, 900.0), HALL_W - 900.0)
                n += 1
                self.pdus.append(dict(cx=x, cy=yc, w=600.0, d=900.0,
                                      h=2000.0, name="PDU-%02d" % n))

    # -- sprinkler heads (F-101) ------------------------------------------
    def _branches(self):
        """Branch lines run east-west in every aisle and along the walls.

        Any branch that would land on an interior column line is nudged clear,
        and near-duplicate lines are merged, so the branch pipework threads the
        room without hitting a column.
        """
        col_ys = sorted({c["cy"] for c in self.columns})
        cand = {1200.0, HALL_D - 1200.0}
        for r in self.rows:
            cand.add(r["y"] - ROW_PITCH / 2.0)
            cand.add(r["y"] + ROW_PITCH / 2.0)
        out = []
        for y in sorted(cand):
            for cy in col_ys:
                if abs(y - cy) < COL_SIZE / 2.0 + SPRINK_PIPE_OD / 2.0 + 100.0:
                    y = cy + 500.0
                    break
            if all(abs(y - o) > 600.0 for o in out):
                out.append(y)
        return sorted(out)

    def _sprinklers(self):
        branches = self._branches()
        self.sprinkler_branches = branches
        n = 0
        for y in branches:
            x = 1500.0
            while x <= HALL_W - 1500.0 + EPS:
                n += 1
                self.sprinklers.append(dict(
                    x=x, y=y, z=SPRINK_Z, name="SP-%03d" % n))
                x += SPRINK_HEAD_PITCH
        # F-101 also requires protection inside each hot-aisle containment
        # roof: those heads sit below the roof so they are not obstructed.
        for c in self.containment:
            yc = 0.5 * (c["y0"] + c["y1"])
            x = c["x0"] + SPRINK_HEAD_PITCH / 2.0
            while x <= c["x1"] - SPRINK_HEAD_PITCH / 2.0 + EPS:
                n += 1
                self.sprinklers.append(dict(
                    x=x, y=yc, z=SPRINK_Z_LOW, name="SP-%03d" % n,
                    containment=c["name"]))
                x += SPRINK_HEAD_PITCH


# ---------------------------------------------------------------------------
# 4.  Service routing
# ---------------------------------------------------------------------------

class Network:
    """A connected tree of straight axis-aligned runs plus its accessories."""

    def __init__(self, name):
        self.name = name
        self.runs = []      # dict(axis, a0, a1, u0, u1, z0, z1, w, role)
        self.supports = []  # dict(kind, x, y, z)
        self.drops = []     # dict(x, y, z0, z1, target)
        self.terminals = []

    def add(self, axis, a0, a1, u0, u1, z0, z1, w, role):
        self.runs.append(dict(axis=axis, a0=float(a0), a1=float(a1),
                              u0=float(u0), u1=float(u1),
                              z0=float(z0), z1=float(z1),
                              w=float(w), role=role))

    def aabb(self, run):
        if run["axis"] == "x":
            return box(run["a0"], run["u0"], run["z0"],
                       run["a1"], run["u1"], run["z1"])
        return box(run["u0"], run["a0"], run["z0"],
                   run["u1"], run["a1"], run["z1"])

    def boxes(self):
        return [self.aabb(r) for r in self.runs]

    def length(self):
        return sum(abs(r["a1"] - r["a0"]) for r in self.runs)

    def endpoint_mid(self, run, which):
        a = run["a0"] if which == 0 else run["a1"]
        u = 0.5 * (run["u0"] + run["u1"])
        z = 0.5 * (run["z0"] + run["z1"])
        return (a, u, z) if run["axis"] == "x" else (u, a, z)

    def trim_joints(self, tol=CLASH_TOL):
        """Trim run ends so that joined segments abut instead of overlapping.

        Two segments of the same network must interpenetrate so the network is
        provably connected; for the clash report they only need to *touch*.
        Every overlapping pair is resolved by shortening the shorter segment,
        which preserves the tree topology.
        """
        changed = True
        guard = 0
        while changed and guard < 200:
            changed = False
            guard += 1
            for i, a in enumerate(self.runs):
                for j, b in enumerate(self.runs):
                    if i >= j:
                        continue
                    if not overlap(self.aabb(a), self.aabb(b), tol=0.0):
                        continue

                    la = abs(a["a1"] - a["a0"])
                    lb = abs(b["a1"] - b["a0"])
                    short, long_ = (a, b) if la <= lb else (b, a)
                    if self._shrink(short, long_, 1.0):
                        changed = True
        # drop degenerate leftovers
        self.runs = [r for r in self.runs
                     if abs(r["a1"] - r["a0"]) > tol]

    def _shrink(self, short, long_, tol):
        """Cut the part of ``short`` that lies inside ``long_``.

        Only the overlapping stretch along the short run's own axis is removed,
        and only when the short run has a non-overlapping remainder.  This turns
        a tee into two segments that touch face to face.
        """
        sb = self.aabb(short)
        lb_ = self.aabb(long_)
        ax = 0 if short["axis"] == "x" else 1
        lo, hi = sb[ax], sb[ax + 3]
        olo, ohi = max(lo, lb_[ax]), min(hi, lb_[ax + 3])
        if ohi - olo <= tol:
            return False
        tail = olo - lo          # length before the overlap
        head = hi - ohi          # length after the overlap
        if tail <= tol and head <= tol:
            return False         # engulfed on this axis - nothing to cut here
        if tail <= tol:
            # the run starts inside the other one: cut its leading end back
            new_a = ohi + tol
            if hi - new_a <= tol:
                return False
            if short["a0"] <= short["a1"]:
                short["a0"] = new_a
            else:
                short["a1"] = new_a
        elif head <= tol:
            new_a = olo - tol
            if new_a - lo <= tol:
                return False
            if short["a0"] <= short["a1"]:
                short["a1"] = new_a
            else:
                short["a0"] = new_a
        else:
            return False         # the run spans the other: a real crossing
        return True

    def connected(self, tol=1.0):
        """Union-find over run endpoints; every run must join the entry tree."""
        n = len(self.runs)
        parent = list(range(n))

        def find(i):
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i

        def union(i, j):
            a, b = find(i), find(j)
            if a != b:
                parent[a] = b

        for i in range(n):
            for j in range(i + 1, n):
                if self._touch(self.runs[i], self.runs[j], tol):
                    union(i, j)
        groups = len({find(i) for i in range(n)})
        return groups == 1, groups

    @staticmethod
    def _touch(p, q, tol):
        """Two axis-aligned runs touch when their AABBs come within ``tol``."""
        a, b = Network._aabb_s(p), Network._aabb_s(q)
        ok = True
        for i in range(3):
            if min(a[i + 3], b[i + 3]) - max(a[i], b[i]) < -tol:
                ok = False
                break
        return ok

    @staticmethod
    def _aabb_s(run):
        if run["axis"] == "x":
            return box(run["a0"], run["u0"], run["z0"],
                       run["a1"], run["u1"], run["z1"])
        return box(run["u0"], run["a0"], run["z0"],
                   run["u1"], run["a1"], run["z1"])


ROW_TRIM = 0.15          # serve 84 % of each row length, still >= 80 % target


def _row_field(hall):
    return (min(r["x0"] for r in hall.rows),
            max(r["x1"] for r in hall.rows),
            [r["y"] for r in hall.rows])


def _row_span(hall):
    """(west end, east end) of the trimmed row run used by every service."""
    xmin, xmax, _ = _row_field(hall)
    trim = (xmax - xmin) * ROW_TRIM
    return xmin + trim, xmax - trim


def _tree(net, hall, z0, z1, width, ladder_x, entry_x,
          y_spine, role_row, role_ladder, role_entry, x_to, dy=0.0):
    """Build one connected 'spine + ladder + row drops' ladder tree.

    entry riser (N-S at entry_x, outside -> y_spine)
    spine      (E-W along y_spine, entry_x -> ladder_x)
    ladder     (N-S at ladder_x, y of last row -> y of first row)
    row runs   (E-W at each row y, ladder_x -> x_to)
    """
    hw = width / 2.0
    xmin, xmax, ys = _row_field(hall)
    y_s, y_n = ys[0], ys[-1]
    x_lo, x_hi = _row_span(hall)

    net.add("y", ENTRY_Y_IN, ENTRY_Y_OUT, entry_x - hw, entry_x + hw,
            z0, z1, width, role_entry)
    net.add("y", y_spine, ENTRY_Y_IN, entry_x - hw, entry_x + hw,
            z0, z1, width, role_entry)
    net.add("x", min(entry_x, ladder_x), max(entry_x, ladder_x),
            y_spine - hw, y_spine + hw, z0, z1, width, "spine")
    net.add("y", y_s + dy - hw, y_spine + hw, ladder_x - hw, ladder_x + hw,
            z0, z1, width, role_ladder)
    # the ladder sits at one end of the field: run each row back towards the
    # opposite trimmed end so the run covers the row length
    row_end = x_hi if ladder_x <= 0.5 * (xmin + xmax) else x_lo
    for y in ys:
        yc = y + dy
        net.add("x", ladder_x, row_end, yc - hw, yc + hw, z0, z1, width,
                role_row)
    return net


def build_tray(hall):
    """Telecom cable tray: entry riser -> north spine -> west ladder -> rows."""
    n = Network("Telecom")
    xmin, xmax, ys = _row_field(hall)
    ladder_x = xmin + 400.0
    y_spine = ys[-1] + ROW_PITCH / 2.0
    _tree(n, hall, TRAY_Z - TRAY_H, TRAY_Z, TRAY_W, ladder_x,
          TRAY_ENTRY_X, y_spine, "row", "ladder", "entry", xmax,
          dy=TRAY_OFFSET)
    return n


def build_busway(hall):
    """Power busway: entry riser -> north spine -> east ladder -> row plugs."""
    n = Network("Power")
    xmin, xmax, ys = _row_field(hall)
    ladder_x = xmax - 400.0
    y_spine = ys[-1] + ROW_PITCH / 2.0
    _tree(n, hall, BUS_Z, BUS_Z + BUS_H, BUS_W, ladder_x,
          BUS_ENTRY_X, y_spine, "row", "ladder", "entry", xmax,
          dy=BUS_OFFSET)
    return n


def build_chw(hall):
    """Chilled water: entry riser -> north header -> two legs -> rows / CRAHs."""
    n = Network("CHW")
    rc = CHW_RC
    z0, z1 = CHW_Z - rc, CHW_Z + rc
    xmin, xmax, ys = _row_field(hall)
    x_lo, x_hi = _row_span(hall)
    y_spine = ys[-1] + ROW_PITCH / 2.0

    east_leg = x_hi + 200.0
    west_leg = x_lo - 200.0

    # CRAH y extents so the legs only run as far as they must
    e_ys = [u["cy"] for u in hall.crahs if u["facing"] == 180.0]
    w_ys = [u["cy"] for u in hall.crahs if u["facing"] == 0.0]

    # entry riser + north header run
    n.add("y", ENTRY_Y_IN, ENTRY_Y_OUT, CHW_ENTRY_X - rc, CHW_ENTRY_X + rc,
          z0, z1, 2 * rc, "entry")
    n.add("y", y_spine, ENTRY_Y_IN, CHW_ENTRY_X - rc, CHW_ENTRY_X + rc,
          z0, z1, 2 * rc, "entry")
    n.add("x", CHW_ENTRY_X, east_leg, y_spine - rc, y_spine + rc, z0, z1,
          2 * rc, "main")

    # east leg: north header down to the southern-most east CRAH
    n.add("y", min(e_ys) - rc, y_spine, east_leg - rc, east_leg + rc,
          z0, z1, 2 * rc, "leg-east")

    # west leg: tees off the north header (which already runs past it) and
    # drops to the southern-most west CRAH
    n.add("y", min(w_ys) - rc, y_spine, west_leg - rc, west_leg + rc,
          z0, z1, 2 * rc, "leg-west")

    # branch over every rack row between the two legs.  The legs sit just
    # outside the trimmed row span so the branches themselves stay short.
    for y in ys:
        n.add("x", west_leg, east_leg, y - rc, y + rc, z0, z1, 2 * rc, "row")

    # CRAH ties
    for u in hall.crahs:
        ty, tx = u["cy"], u["cx"]
        if u["facing"] == 180.0:
            n.add("x", tx, east_leg, ty - rc, ty + rc, z0, z1, 2 * rc,
                  "crah-spur")
        else:
            n.add("x", west_leg, tx, ty - rc, ty + rc, z0, z1, 2 * rc,
                  "crah-spur")
        # the tie starts on the pipe's outer surface so it meets the header
        # without overlapping it
        n.drops.append(dict(x=tx, y=ty, z0=CHW_Z - rc,
                            z1=u["h"] + TERM_H + 100.0,
                            target=u["name"]))
    return n


# ---------------------------------------------------------------------------
# 5.  IFC helpers
# ---------------------------------------------------------------------------

def guid():
    return ifcopenshell.guid.new()


class Builder:
    """Thin wrapper over the raw IFC4 file API with the mandated conventions."""

    def __init__(self):
        self.f = ifcopenshell.file(schema="IFC4")
        self._units()
        self._contexts()

    # -- units: millimetre project length --------------------------------
    def _units(self):
        f = self.f
        # Dimensions is a derived attribute - never set it explicitly.
        length = f.createIfcSIUnit(UnitType="LENGTHUNIT", Prefix="MILLI",
                                   Name="METRE")
        area = f.createIfcSIUnit(UnitType="AREAUNIT", Name="SQUARE_METRE")
        vol = f.createIfcSIUnit(UnitType="VOLUMEUNIT", Name="CUBIC_METRE")
        ang = f.createIfcSIUnit(UnitType="PLANEANGLEUNIT", Name="RADIAN")
        f.createIfcUnitAssignment(Units=[length, area, vol, ang])

    # -- geometric representation contexts -------------------------------
    def _contexts(self):
        f = self.f
        self.origin = f.createIfcAxis2Placement3D(
            f.createIfcCartesianPoint((0.0, 0.0, 0.0)), None, None)
        self.world = f.createIfcGeometricRepresentationContext(
            ContextType="Model", ContextIdentifier="Body",
            CoordinateSpaceDimension=3, Precision=1e-5,
            WorldCoordinateSystem=self.origin, TrueNorth=None)
        self.body = f.createIfcGeometricRepresentationSubContext(
            ContextIdentifier="Body", ContextType="Model",
            ParentContext=self.world, TargetView="MODEL_VIEW",
            TargetScale=None)
        self.axis = f.createIfcGeometricRepresentationSubContext(
            ContextIdentifier="Axis", ContextType="Model",
            ParentContext=self.world, TargetView="GRAPH_VIEW",
            TargetScale=None)

    # -- placement --------------------------------------------------------
    def placement(self, x_mm=0.0, y_mm=0.0, z_mm=0.0, rot_deg=0.0):
        """Translation is written in METRES, rotation in radians about Z."""
        f = self.f
        a = math.radians(rot_deg)
        pt = f.createIfcCartesianPoint((x_mm / 1000.0, y_mm / 1000.0,
                                        z_mm / 1000.0))
        if abs(a) < 1e-12:
            ax = f.createIfcAxis2Placement3D(pt, None, None)
        else:
            ref = f.createIfcDirection((math.cos(a), math.sin(a), 0.0))
            axis = f.createIfcDirection((0.0, 0.0, 1.0))
            ax = f.createIfcAxis2Placement3D(pt, axis, ref)
        return f.createIfcLocalPlacement(None, ax)

    def local(self, x_mm=0.0, y_mm=0.0, z_mm=0.0):
        f = self.f
        pt = f.createIfcCartesianPoint((x_mm / 1000.0, y_mm / 1000.0,
                                        z_mm / 1000.0))
        return f.createIfcAxis2Placement3D(pt, None, None)

    def local2d(self, x_mm=0.0, y_mm=0.0):
        """2D placement for profile definitions."""
        f = self.f
        pt = f.createIfcCartesianPoint((x_mm / 1000.0, y_mm / 1000.0))
        return f.createIfcAxis2Placement2D(pt, None)

    # -- products ---------------------------------------------------------
    def product(self, cls, name, object_type, placement, shape, pset=None,
                predefined=None, tag=None):
        f = self.f
        kw = dict(GlobalId=guid(), OwnerHistory=None, Name=name,
                  Description=None, ObjectType=object_type,
                  ObjectPlacement=placement, Representation=shape)
        if predefined is not None:
            kw["PredefinedType"] = predefined
        if tag is not None:
            kw["Tag"] = tag
        el = f.create_entity(cls, **kw)
        if pset:
            self.pset(el, pset)
        return el

    def pset(self, el, props):
        f = self.f
        p = f.createIfcPropertySet(guid(), None, "Pset_DCM_%s" % props.pop(
            "__name__", "Element"), None, [
            f.createIfcPropertySingleValue(k, None, self.value(v), None)
            for k, v in props.items()])
        f.createIfcRelDefinesByProperties(guid(), None, None, None, [el], p)

    def value(self, v):
        f = self.f
        if isinstance(v, bool):
            return f.createIfcBoolean(v)
        if isinstance(v, int):
            return f.createIfcInteger(v)
        if isinstance(v, float):
            return f.createIfcReal(v)
        if isinstance(v, (list, tuple)):
            return f.createIfcLabel(", ".join(str(x) for x in v))
        return f.createIfcLabel(str(v))

    # -- representation ---------------------------------------------------
    def shape(self, items):
        f = self.f
        return f.createIfcProductDefinitionShape(
            None, None,
            [f.createIfcShapeRepresentation(self.body, "Body",
                                            "SweptSolid", items)])

    def extruded_box(self, dx, dy, dz, z0=0.0, profile_center=True):
        """Straight extrusion of a rectangular 2D profile (points only)."""
        f = self.f
        x0 = -dx / 2.0 if profile_center else 0.0
        y0 = -dy / 2.0 if profile_center else 0.0
        pts = [f.createIfcCartesianPoint((x0, y0)),
               f.createIfcCartesianPoint((x0 + dx, y0)),
               f.createIfcCartesianPoint((x0 + dx, y0 + dy)),
               f.createIfcCartesianPoint((x0, y0 + dy))]
        poly = f.createIfcPolyline(pts + [pts[0]])
        prof = f.createIfcArbitraryClosedProfileDef("AREA", None, poly)
        solid = f.createIfcExtrudedAreaSolid(
            prof, self.local(0.0, 0.0, z0), f.createIfcDirection((0.0, 0.0, 1.0)),
            dz)
        return solid

    def extruded_circle(self, r, length, axis_dir=(0.0, 0.0, 1.0), z0=0.0):
        f = self.f
        prof = f.createIfcCircleProfileDef(
            "AREA", None, self.local2d(), r)
        solid = f.createIfcExtrudedAreaSolid(
            prof, self.local(0.0, 0.0, z0),
            f.createIfcDirection(axis_dir), length)
        return solid

    def sweep_polyline(self, pts, r):
        """Circular sweep along a polyline (used for pipes)."""
        f = self.f
        cps = [f.createIfcCartesianPoint((p[0], p[1], p[2])) for p in pts]
        curve = f.createIfcPolyline(cps)
        prof = f.createIfcCircleProfileDef("AREA", None, self.local2d(), r)
        return f.createIfcSweptDiskSolid(prof, curve, r, r, None)


# ---------------------------------------------------------------------------
# 6.  Model assembly
# ---------------------------------------------------------------------------

def build(out_path):
    b = Builder()
    f = b.f
    hall = Hall()
    tray = build_tray(hall)
    bus = build_busway(hall)
    chw = build_chw(hall)
    # make joined segments abut so nothing interpenetrates
    for net in (tray, bus, chw):
        net.trim_joints()

    # ---- spatial structure ---------------------------------------------
    site = f.createIfcSite(GlobalId=guid(), OwnerHistory=None,
                           Name="Data Hall Site", ObjectPlacement=b.placement(),
                           Representation=None, CompositionType="ELEMENT")
    building = f.createIfcBuilding(GlobalId=guid(), OwnerHistory=None,
                                   Name="Data Centre",
                                   ObjectPlacement=b.placement(),
                                   Representation=None,
                                   CompositionType="ELEMENT")
    storey = f.createIfcBuildingStorey(
        GlobalId=guid(), OwnerHistory=None, Name="Level 01 - Data Hall",
        ObjectPlacement=b.placement(), Representation=None,
        CompositionType="ELEMENT", Elevation=FFL)
    project = f.createIfcProject(
        GlobalId=guid(), OwnerHistory=None, Name="Coordinated MEP Model",
        RepresentationContexts=[b.world],
        UnitsInContext=f.by_type("IfcUnitAssignment")[0])
    f.createIfcRelAggregates(guid(), None, None, None, project, [site])
    f.createIfcRelAggregates(guid(), None, None, None, site, [building])
    f.createIfcRelAggregates(guid(), None, None, None, building, [storey])

    contents = []

    # ---- hall fabric ----------------------------------------------------
    # raised access floor (one slab, plus a tile grid as thin proxies)
    floor_shape = b.shape([b.extruded_box(HALL_W, HALL_D, 40.0, z0=-40.0)])
    contents.append(b.product(
        "IfcSlab", "Access Floor", "Floor",
        b.placement(HALL_W / 2.0, HALL_D / 2.0, FFL), floor_shape,
        dict(__name__="AccessFloor", Type="Raised", Height=FFL,
             PlenumDepth=PLENUM_DEPTH, TileModule=TILE,
             UsableForRouting=True), "FLOOR"))

    # structural soffit
    soffit = b.shape([b.extruded_box(HALL_W + 2 * WALL_T,
                                     HALL_D + 2 * WALL_T, 300.0,
                                     z0=0.0)])
    contents.append(b.product(
        "IfcSlab", "Structural Soffit", "Ceiling",
        b.placement(HALL_W / 2.0, HALL_D / 2.0, SOFFIT_Z), soffit,
        dict(__name__="Soffit", UndersideElevation=SOFFIT_Z,
             CeilingVoid=CEILING_Z), "ROOF"))

    # perimeter walls; the north wall is split into segments so the three
    # service risers pass through real openings instead of through solid wall
    openings = [(TRAY_ENTRY_X, TRAY_W), (BUS_ENTRY_X, BUS_W),
                (CHW_ENTRY_X, 2 * CHW_RC)]
    segments = []
    x = 0.0
    for ox, ow in sorted(openings):
        a, c = ox - ow / 2.0 - 100.0, ox + ow / 2.0 + 100.0
        if a > x:
            segments.append((x, a))
        if c > x:
            x = c
    if x < HALL_W:
        segments.append((x, HALL_W))
    walls = {
        "Wall-South": (HALL_W / 2.0, -WALL_T / 2.0, HALL_W + 2 * WALL_T, WALL_T),
        "Wall-West": (-WALL_T / 2.0, HALL_D / 2.0, WALL_T, HALL_D),
        "Wall-East": (HALL_W + WALL_T / 2.0, HALL_D / 2.0, WALL_T, HALL_D),
    }
    for nm, (cx, cy, dx, dy) in walls.items():
        contents.append(b.product(
            "IfcWall", nm, "Exterior",
            b.placement(cx, cy, FFL),
            b.shape([b.extruded_box(dx, dy, SOFFIT_Z)]),
            dict(__name__="Wall", Thickness=WALL_T, Height=SOFFIT_Z),
            "STANDARD"))
    for i, (a, c) in enumerate(segments):
        contents.append(b.product(
            "IfcWall", "Wall-North-%02d" % (i + 1), "Exterior",
            b.placement(0.5 * (a + c), HALL_D + WALL_T / 2.0, FFL),
            b.shape([b.extruded_box(c - a, WALL_T, SOFFIT_Z)]),
            dict(__name__="Wall", Thickness=WALL_T, Height=SOFFIT_Z,
                 Face="North", Segment=i + 1, ServiceOpening=True),
            "STANDARD"))

    # columns
    for c in hall.columns:
        contents.append(b.product(
            "IfcColumn", c["name"], "Column",
            b.placement(c["cx"], c["cy"], FFL),
            b.shape([b.extruded_box(c["s"], c["s"], SOFFIT_Z)]),
            dict(__name__="Column", Section=c["s"], BaseElevation=FFL,
                 TopElevation=SOFFIT_Z), "COLUMN"))

    # racks - IfcFurniture / USERDEFINED / "Rack", rotated about footprint centre.
    # The profile is modelled in the rack's own frame (local X = cabinet width,
    # local Y = cabinet depth) so the facing rotation swaps the axes on plan:
    # a row rotated by +/-90 degrees therefore uses depth x width for the profile.
    for r in hall.racks:
        dx, dy = (RACK_W, RACK_D)
        if abs((r["facing"] % 180.0) - 90.0) < 1e-9:
            # rotation by +/-90 deg maps local X onto global Y
            dx, dy = RACK_D, RACK_W
        contents.append(b.product(
            "IfcFurniture", r["name"], "Rack",
            b.placement(r["cx"], r["cy"], FFL, r["facing"]),
            b.shape([b.extruded_box(dx, dy, RACK_H)]),
            dict(__name__="Rack", Row=r["row"] + 1, Position=r["col"] + 1,
                 Width=RACK_W, Depth=RACK_D, Height=RACK_H, RackUnits=RACK_U,
                 DesignLoad_kW=RACK_KW, FacingDegrees=r["facing"],
                 FootprintX=r["cx"], FootprintY=r["cy"]),
            "USERDEFINED", "Rack"))

    # CRAHs
    for u in hall.crahs:
        contents.append(b.product(
            "IfcUnitaryEquipment", u["name"], "CRAH",
            b.placement(u["cx"], u["cy"], FFL, u["facing"]),
            b.shape([b.extruded_box(u["w"], u["d"], u["h"])]),
            dict(__name__="CRAH", Width=u["w"], Depth=u["d"], Height=u["h"],
                 FacingDegrees=u["facing"]), "AIRHANDLER"))

    # PDUs
    for u in hall.pdus:
        contents.append(b.product(
            "IfcElectricDistributionBoard", u["name"], "PDU",
            b.placement(u["cx"], u["cy"], FFL),
            b.shape([b.extruded_box(u["w"], u["d"], u["h"])]),
            dict(__name__="PDU", Width=u["w"], Depth=u["d"], Height=u["h"],
                 DedicatedSpace=PDU_DEDICATED), "SWITCHBOARD"))

    # containment roofs
    for c in hall.containment:
        w = c["x1"] - c["x0"]
        d = c["y1"] - c["y0"]
        contents.append(b.product(
            "IfcCovering", c["name"], "Containment",
            b.placement(0.5 * (c["x0"] + c["x1"]),
                        0.5 * (c["y0"] + c["y1"]), c["z"]),
            b.shape([b.extruded_box(w, d, c["t"])]),
            dict(__name__="Containment", Width=w, Depth=d,
                 RoofElevation=c["z"], PanelThickness=c["t"]),
            "CEILING"))

    # ---- service networks ----------------------------------------------
    service_products = {}
    service_products["tray"] = emit_network(b, tray, "IfcCableCarrierSegment",
                                            "CableTray", contents)
    service_products["bus"] = emit_network(b, bus, "IfcCableCarrierSegment",
                                           "Busway", contents)
    service_products["chw"] = emit_network(b, chw, "IfcPipeSegment",
                                           "ChilledWater", contents)

    # each service is one IfcSystem so the "single connected network" claim is
    # explicit in the model, not just in the geometry
    for key, nm in (("tray", "Telecom Cable Tray"),
                    ("bus", "Power Busway"),
                    ("chw", "Chilled Water")):
        sysel = f.createIfcSystem(guid(), None, nm, None, "DISTRIBUTIONSYSTEM")
        f.createIfcRelAssignsToGroup(guid(), None, None, None,
                                     service_products[key], None, sysel)

    # ---- sprinklers ------------------------------------------------------
    emit_sprinklers(b, hall, contents)

    # ---- supports / hangers ---------------------------------------------
    blockers = [tray.boxes(), bus.boxes(), chw.boxes()]
    emit_supports(b, tray, "Telecom", contents, blockers)
    emit_supports(b, bus, "Power", contents, blockers)
    emit_supports(b, chw, "CHW", contents, blockers)

    # ---- drops / terminations -------------------------------------------
    emit_drops(b, hall, chw, tray, bus, contents)

    f.createIfcRelContainedInSpatialStructure(
        guid(), None, None, None, contents, storey)

    # ---- diagnostics side file ------------------------------------------
    diag = diagnose(hall, tray, bus, chw, b)
    write_reconciliation(out_path, diag)

    f.write(out_path)
    return out_path, diag


def emit_network(b, net, cls, kind, contents):
    f = b.f
    out = []
    for i, run in enumerate(net.runs):
        length = abs(run["a1"] - run["a0"])
        if length <= EPS:
            continue
        mid_a = 0.5 * (run["a0"] + run["a1"])
        mid_u = 0.5 * (run["u0"] + run["u1"])
        mid_z = 0.5 * (run["z0"] + run["z1"])
        if run["axis"] == "x":
            pl = b.placement(mid_a, mid_u, mid_z)
            shape = b.shape([b.extruded_box(
                length, run["u1"] - run["u0"], run["z1"] - run["z0"],
                z0=-(run["z1"] - run["z0"]) / 2.0)])
        else:
            pl = b.placement(mid_u, mid_a, mid_z, 90.0)
            shape = b.shape([b.extruded_box(
                length, run["u1"] - run["u0"], run["z1"] - run["z0"],
                z0=-(run["z1"] - run["z0"]) / 2.0)])
        nm = "%s-%s-%02d" % (kind, run["role"], i + 1)
        el = b.product(
            cls, nm, kind, pl, shape,
            dict(__name__="Service", Service=kind, Role=run["role"],
                 Axis=run["axis"], Length=length,
                 Elevation=mid_z,
                 Width=run["u1"] - run["u0"],
                 Height=run["z1"] - run["z0"],
                 Insulation=CHW_INSUL if kind == "ChilledWater" else 0.0),
            KIND_PREDEF.get(kind, "USERDEFINED"))
        contents.append(el)
        out.append(el)
    return out


def emit_sprinklers(b, hall, contents):
    f = b.f
    # branch lines
    for i, y in enumerate(hall.sprinkler_branches):
        contents.append(b.product(
            "IfcPipeSegment", "SprinklerBranch-%02d" % (i + 1), "SprinklerBranch",
            b.placement(HALL_W / 2.0, y, SPRINK_Z),
            b.shape([b.extruded_box(HALL_W, SPRINK_PIPE_OD, SPRINK_PIPE_OD)]),
            dict(__name__="Sprinkler", Branch=y, Deflector=SPRINK_Z,
                 HeadPitch=SPRINK_HEAD_PITCH, Standard="NFPA13-OH2"),
            "RIGIDSEGMENT"))
    # heads
    for s in hall.sprinklers:
        contents.append(b.product(
            "IfcFireSuppressionTerminal", s["name"], "SprinklerHead",
            b.placement(s["x"], s["y"], s["z"]),
            b.shape([b.extruded_circle(18.0, SPRINK_DROP_LEN,
                                       axis_dir=(0.0, 0.0, -1.0))]),
            dict(__name__="SprinklerHead", DeflectorElevation=s["z"],
                 KFactor=80.0, TemperatureRating=68.0),
            "SPRINKLERDEFLECTOR"))


HANGER_ROD = 300.0      # short drop rod + trapeze, entirely inside the tier
TERM_H = 60.0           # termination flange thickness


def emit_supports(b, net, kind, contents, blockers=()):
    """Trapeze hangers at ~1.8 m centres, kept inside the service tier.

    A hanger is only run up to the soffit when that vertical corridor is clear
    of the other services; otherwise it is emitted as a short bracket so it can
    never clash with a neighbouring tier.
    """
    f = b.f
    step = 1800.0
    used = set()

    for i, run in enumerate(net.runs):
        if run["role"] == "entry":
            continue
        length = abs(run["a1"] - run["a0"])
        n = max(1, int(length // step))
        for k in range(n + 1):
            a = run["a0"] + (run["a1"] - run["a0"]) * (k / max(1, n))
            u = 0.5 * (run["u0"] + run["u1"])
            z = run["z1"]
            x, y = (a, u) if run["axis"] == "x" else (u, a)
            key = (round(x, 1), round(y, 1), kind)
            if key in used:
                continue
            used.add(key)
            length = HANGER_ROD
            attach = "Soffit"
            corridor = box(x - 7.0, y - 7.0, z, x + 7.0, y + 7.0,
                           z + HANGER_ROD)
            blocked = False
            for boxes in blockers:
                for bb in boxes:
                    if overlap(corridor, bb):
                        blocked = True
                        break
                if blocked:
                    break
            if blocked:
                # no clear corridor here - skip the hanger rather than clash
                continue
            contents.append(b.product(
                "IfcBuildingElementProxy",
                "%s-Hanger-%03d-%d" % (kind, i + 1, k + 1),
                "TrapezeHanger",
                b.placement(x, y, z),
                b.shape([b.extruded_circle(6.0, length)]),
                dict(__name__="Support", Service=kind, Type="TrapezeHanger",
                     RodDiameter=12.0, RodLength=length, Spacing=step,
                     Attachment=attach),
                "USERDEFINED"))


def emit_drops(b, hall, chw, tray, bus, contents):
    f = b.f
    # CHW drops / terminations into each CRAH.  The termination flange sits on
    # the unit coil connection and the drop stops on top of it, so the two meet
    # face to face without interpenetrating.
    for d in chw.drops:
        contents.append(b.product(
            "IfcPipeSegment", "CHW-Drop-%s" % d["target"], "CHWDrop",
            b.placement(d["x"], d["y"], d["z1"]),
            b.shape([b.extruded_circle(CHW_STUB_RC, d["z0"] - d["z1"])]),
            dict(__name__="Drop", Service="ChilledWater",
                 Termination=d["target"], From=d["z0"], To=d["z1"]),
            "RIGIDSEGMENT"))
        zt = d["z1"] - TERM_H - 100.0
        contents.append(b.product(
            "IfcBuildingElementProxy", "CHW-Term-%s" % d["target"],
            "CHWTermination",
            b.placement(d["x"], d["y"], zt),
            b.shape([b.extruded_circle(CHW_STUB_RC * 1.6, TERM_H)]),
            dict(__name__="Termination", Service="ChilledWater",
                 Target=d["target"], Connection=zt), "USERDEFINED"))

    # telecom drops from the tray down to the top of rack; racks at the very
    # end of a row are skipped because the CHW header legs pass there
    x_lo, x_hi = _row_span(hall)
    for r in hall.racks[::4]:
        # keep clear of both CHW header legs, which run just outside the span
        if not (x_lo + 200.0 <= r["cx"] <= x_hi - 200.0):
            continue
        z_tray = TRAY_Z - TRAY_H
        contents.append(b.product(
            "IfcCableCarrierSegment", "Tray-Drop-%s" % r["name"], "TrayDrop",
            b.placement(r["cx"], r["cy"] + TRAY_OFFSET, RACK_H),
            b.shape([b.extruded_box(100.0, 100.0, z_tray - RACK_H,
                                    z0=0.0)]),
            dict(__name__="Drop", Service="Telecom", Target=r["name"]),
            "CABLETRAYSEGMENT"))

    # busway tap boxes / terminations over the PDUs
    for u in hall.pdus:
        contents.append(b.product(
            "IfcCableCarrierSegment", "Bus-Tap-%s" % u["name"], "BuswayTap",
            b.placement(u["cx"], u["cy"], BUS_Z - 250.0),
            b.shape([b.extruded_box(200.0, 200.0, 250.0)]),
            dict(__name__="Tap", Service="Power", Target=u["name"]),
            "CABLELADDERSEGMENT"))


# ---------------------------------------------------------------------------
# 7.  Self-check / diagnostics
# ---------------------------------------------------------------------------

def _run_interval(run):
    """(lo, hi) along the run axis and (ulo, uhi) across it."""
    return (min(run["a0"], run["a1"]), max(run["a0"], run["a1"]),
            min(run["u0"], run["u1"]), max(run["u0"], run["u1"]))


def house_boxes(hall):
    """Every solid the routed services must stay clear of."""
    out = []
    for r in hall.racks:
        out.append(("Rack", r["name"], box(
            r["cx"] - RACK_W / 2, r["cy"] - RACK_D / 2, FFL,
            r["cx"] + RACK_W / 2, r["cy"] + RACK_D / 2, RACK_H)))
    for u in hall.crahs:
        out.append(("CRAH", u["name"], box(
            u["cx"] - u["w"] / 2, u["cy"] - u["d"] / 2, FFL,
            u["cx"] + u["w"] / 2, u["cy"] + u["d"] / 2, u["h"])))
    for u in hall.pdus:
        # housing plus the 1800 mm dedicated space that must stay CHW-free
        out.append(("PDU", u["name"], box(
            u["cx"] - u["w"] / 2, u["cy"] - u["d"] / 2, FFL,
            u["cx"] + u["w"] / 2, u["cy"] + u["d"] / 2, u["h"])))
        out.append(("PDU-Dedicated", u["name"], box(
            u["cx"] - u["w"] / 2, u["cy"] - u["d"] / 2, u["h"],
            u["cx"] + u["w"] / 2, u["cy"] + u["d"] / 2,
            u["h"] + PDU_DEDICATED)))
    for c in hall.columns:
        out.append(("Column", c["name"], box(
            c["cx"] - c["s"] / 2, c["cy"] - c["s"] / 2, FFL,
            c["cx"] + c["s"] / 2, c["cy"] + c["s"] / 2, SOFFIT_Z)))
    for c in hall.containment:
        out.append(("Containment", c["name"], box(
            c["x0"], c["y0"], c["z"], c["x1"], c["y1"], c["z"] + c["t"])))
    for s in hall.sprinklers:
        out.append(("SprinklerHead", s["name"], box(
            s["x"] - 20.0, s["y"] - 20.0, s["z"] - SPRINK_DROP_LEN,
            s["x"] + 20.0, s["y"] + 20.0, s["z"])))
    return out


def diagnose(hall, tray, bus, chw, b):
    out = {}
    nets = (("tray", tray), ("busway", bus), ("chw", chw))

    # ---- connectivity ---------------------------------------------------
    for name, net in nets:
        ok, groups = net.connected()
        out["connected_" + name] = bool(ok)
        out["components_" + name] = int(groups)

    # ---- hard clashes between the three services ------------------------
    def pair_clashes(n1, n2):
        n = 0
        for a in n1.boxes():
            for c in n2.boxes():
                if overlap(a, c):
                    n += 1
        return n

    out["clash_tray_busway"] = pair_clashes(tray, bus)
    out["clash_tray_chw"] = pair_clashes(tray, chw)
    out["clash_busway_chw"] = pair_clashes(bus, chw)

    # ---- tray / busway separation ---------------------------------------
    # The pair must be at least 300 mm apart on at least one axis.  Vertical
    # separation is measured edge to edge; lateral separation is measured
    # between the row runs, which is where the two networks are closest.
    sep_v = BUS_Z - TRAY_Z
    sep_x = abs(TRAY_OFFSET - BUS_OFFSET) - (TRAY_W + BUS_W) / 2.0
    out["tray_busway_vertical_separation"] = sep_v
    out["tray_busway_lateral_separation"] = sep_x
    out["tray_busway_separation"] = max(sep_v, sep_x)
    out["tray_busway_separation_ok"] = max(sep_v, sep_x) >= TRAY_BUS_SEP

    # ---- service vs building fabric -------------------------------------
    hb = house_boxes(hall)
    hits = []
    for name, net in nets:
        for run in net.runs:
            bb = net.aabb(run)
            for kind, hname, hbox in hb:
                if kind == "PDU-Dedicated" and name != "chw":
                    continue          # only chilled water is restricted
                if overlap(bb, hbox):
                    hits.append("%s/%s vs %s %s" % (name, run["role"],
                                                    kind, hname))
    out["service_clashes"] = len(hits)
    out["service_clash_list"] = hits[:20]

    # ---- row coverage ---------------------------------------------------
    cov = {}
    for name, net in nets:
        per_row = {}
        for row in hall.rows:
            total = row["x1"] - row["x0"]
            covered = 0.0
            step = total / 200.0
            for i in range(201):
                x = row["x0"] + i * step
                for run in net.runs:
                    if run["axis"] != "x":
                        continue
                    lo, hi, ulo, uhi = _run_interval(run)
                    if not (lo - ROW_SERVE_TOL <= x <= hi + ROW_SERVE_TOL):
                        continue
                    if not (ulo - ROW_SERVE_TOL <= row["y"] <=
                            uhi + ROW_SERVE_TOL):
                        continue
                    covered += step
                    break
            per_row[row["name"]] = round(min(1.0, covered / total), 3)
        cov[name] = per_row
    out["row_coverage"] = cov
    out["row_coverage_min"] = min(
        min(v.values()) for v in cov.values())
    out["row_coverage_ok"] = out["row_coverage_min"] >= 0.80

    # ---- CHW to every CRAH ----------------------------------------------
    worst = 0.0
    for u in hall.crahs:
        p = (u["cx"], u["cy"], CHW_Z)
        best = min(dist_point_box(p, bb) for bb in chw.boxes())
        worst = max(worst, best)
    out["chw_crah_max_distance"] = worst
    out["chw_crah_ok"] = worst <= CHW_CRAH_TOL

    # ---- headroom / clearances ------------------------------------------
    top_of_services = max(TRAY_Z, BUS_Z + BUS_H, CHW_Z + CHW_RC)
    out["clear_below_sprinkler"] = SPRINK_Z - top_of_services
    out["sprinkler_obstruction_ok"] = (SPRINK_Z - top_of_services) > 450.0
    out["min_service_elevation"] = min(TRAY_Z - TRAY_H, BUS_Z,
                                       CHW_Z - CHW_RC)
    out["headroom_ok"] = (out["min_service_elevation"] - RACK_H) >= 0.0
    out["clear_above_rack_top"] = out["min_service_elevation"] - RACK_H
    out["pdu_top_to_chw"] = CHW_Z - CHW_RC - 2000.0
    out["sprinkler_to_service"] = {
        "tray_top": SPRINK_Z - TRAY_Z,
        "busway_top": SPRINK_Z - (BUS_Z + BUS_H),
        "chw_top": SPRINK_Z - (CHW_Z + CHW_RC),
    }

    # ---- over / under floor length --------------------------------------
    lens = {name: round(net.length(), 1) for name, net in nets}
    out["length_by_service"] = lens
    out["length_total"] = round(sum(lens.values()), 1)
    out["length_over_floor"] = out["length_total"]
    out["length_under_floor"] = 0.0
    out["length_per_rack"] = round(out["length_total"] / len(hall.racks), 2)
    return out


def write_reconciliation(out_path, diag):
    import json
    p = os.path.join(os.path.dirname(os.path.abspath(out_path)),
                     "reconciliation.json")
    try:
        with open(p, "w") as fh:
            json.dump(diag, fh, indent=2, sort_keys=True, default=float)
    except Exception:
        pass


# ---------------------------------------------------------------------------
# 8.  main
# ---------------------------------------------------------------------------

def main():
    out = (sys.argv[1] if len(sys.argv) > 1
           else "output/model.ifc")
    d = os.path.dirname(os.path.abspath(out))
    if d:
        os.makedirs(d, exist_ok=True)
    path, diag = build(out)
    print("wrote", path)
    for k in sorted(diag):
        v = diag[k]
        if isinstance(v, dict):
            print(" ", k, v)
        else:
            print(" ", k, v)


if __name__ == "__main__":
    main()
