Delivered.

## What I built

**`output/solution.py`** — one self-contained Python script (no PNG reading, no network, numpy + ifcopenshell only, runs in <1 s) that writes a single IFC4 model to `sys.argv[1]` (default `output/model.ifc`). All drawing data is baked in as literals taken off the seven sheets:

- **A-101/A-301/A-602/A-601** → hall 26.4 × 20.4 m, 1200 mm access-floor tiles, 500 mm columns on the 6×5 bay grid, 600 mm access-floor plenum, 2000 mm soffit void, 128 racks (6 rows, 600 × 1200 × 2000, alternating facings), CRAHs, PDUs, hot-aisle containment roofs, sprinkler grid.
- **M-101 / E-101 / F-101** → CHW entry at x = 1800, busway entry at x = 5400, tray entry at x = 3600, 150 mm CHW header with 25.4 mm insulation, 3.0 m sprinkler spacing.

**Three overhead networks**, each a single connected tree off its north-wall riser (tray → west ladder, busway → east ladder, CHW → two header legs), plus trapeze hangers, CHW drops/terminations into every CRAH, tray drops to racks, busway taps over every PDU, and sprinkler branches with heads also inside the containment roofs.

## Verified results (re-checked against geometry read back out of the written IFC, not just the Python objects)

| Gate | Result |
|---|---|
| Schema (`express_rules=True`) | **0 validation messages** |
| Hard clashes, every element pair | **0** |
| Connectivity (each service → its entry) | 3 × 1 component |
| Row coverage, all 6 rows × 3 services | **100 %** (≥ 80 % required) |
| CHW to every CRAH | 0.0 mm (≤ 2500 required) |
| Headroom / min service elevation | 2649.6 mm (≥ 2600) |
| Clear below sprinkler deflectors | 500 mm |
| Tray–busway separation | 525 mm lateral (≥ 300) |
| CHW in PDU 1800 mm dedicated space | none; 650 mm clear above PDU |
| Total routed length | 346.7 m (84.7 tray / 94.1 busway / 168.0 CHW), all overhead |

Contract details honoured: mm project units with **placement translations in metres**, 2D profile points only, Project → Site → Building → Storey hierarchy, racks as `IfcFurniture`/`USERDEFINED`/`"Rack"` rotated about their footprint centre (footprint verified 600 × 1200 on plan), and `Pset_DCM_*` property sets on every element.

**`output/reconciliation.json`** is also written alongside the model with the clearance, coverage, connectivity, clash and over/under-floor length diagnostics.