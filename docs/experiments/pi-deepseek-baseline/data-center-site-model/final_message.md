The deliverable is complete and fully validated. Let me give a final summary.

## Summary

I delivered **`submission/model.ifc`** — a valid IFC4 STEP model of the Phase-1/Phase-2 data-center campus on parcel `p6_002`.

### Final design (all 17 binding requirements met — 0 failures)
| Building | Footprint (m²) | Phase | Notes |
|---|---|---|---|
| DH_P1 | 4,725 | 1 | 2 storeys, GFA 9,450, aspect 1.19 |
| DH_P2 | 5,040 | 2 | 2 storeys, GFA 10,080, aspect 1.40 (northern hall) |
| SUB | 1,768 | 1 | substation |
| CTP | 1,100 | 1 | cooling plant |
| GEN | 624 | 1 | generator yard (Class H-1), ≥28 m from all occupied structures |
| BERM | 304 | 1 | landscape berm (screens GEN from R1 & R2) |
| RET | 2,448 | 1 | stormwater retention, extruded below grade (max Z = 0) |

**Key metrics**
- Total non-berm/retention footprint: **13,257 m²** ≤ 13,529.6 cap ✓
- Noise at R1/R2: **37.97 / 36.72 dB** ≤ 42.35 ✓
- Retention: 2,448 m² ≥ 1,972 required ✓
- Objective (`MV + 0.3·road`): **325.0** (better than the 454.7 reference) ✓
- **6.4 cost 325.0 ≤ 473** ✓ and **7.1 Phase-1 cost 306.0 ≤ 314** ✓ (both now satisfied)

### Key structural insight
The breakthrough was relocating **DH_P1 into the south-central free block adjacent to the wetland corridor** (x96–171, y18–81) instead of the far SW corner. This shortened both the MV run and the access spur dramatically, letting the design meet *both* design-to-cost caps that earlier layouts couldn't.

### IFC structure (per `docs/ifc_contract.md`)
- One `IfcProject` (SI METRE), one `IfcSite`, 7 `IfcBuilding`s (Body SweptSolid via `IfcExtrudedAreaSolid`/`IfcArbitraryClosedProfileDef`, identity placement, world coords)
- Data halls have 2 `IfcBuildingStorey`s each (elevations 0, 4.5 within the 9 m solid)
- `DCD_Layout` pset per building (LayoutId, LayoutType, Phase, HeightM, GrossFloorAreaM2)
- `DCD_Networks` pset on the site with the roads/MV/graph JSON (single continuous road network from the south entrance at x=178, MV tagged by phase, typed power_feed/utility_feed edges with `via`)

I also left the supporting scripts (`full.py` constraint checker, `gen_ifc.py` generator, `validate_ifc.py` round-trip validator) alongside the deliverable.