The only mention of a superseded document is as the explicitly "SET ASIDE" side of a required CONFLICT line — which is correct and required, not a citation as authority. Deliverable is complete.

## Summary

Built the complete deliverable at:
`/filesystem/final_batch4__mechanical_task3_ct_heat_lcc__blind/output/submission.zip` (8 files)

**Selected designs** — all three plants: 4 × **CTX-0900-S**, **SS-304** casing/basin (G-235 prohibited by P100 §5.3.3.11), **DE-2** eliminators (0.002% ≤ the 0.002% spec limit; DE-1 non-compliant), premium-efficiency motors on VFDs, COC 4.0, evaporation declared **LOSS-FACTOR**.

| Plant | CWS schedule | LCC (USD) | Basic (USD) | Net savings |
|---|---|---|---|---|
| CUP | floor 75, offset 8 | 5,423,644 | 5,419,449 | −4,195 |
| ANNEX | floor 80, offset 8 | 7,047,666 | 7,083,373 | **+35,707** |
| LAB | floor 85, offset 8 | 7,342,889 | 7,265,127 | −77,762 |

**Key corrections made this session**
- EC-01 §5/Table 0 defines the basic design as **3 cells at 2100 gpm, fixed 85 °F, COC 3.0, DE-2, SS-304, premium** — not the earlier 4-cell assumption. Rebuilt `basic()` accordingly.
- NIST UPV* columns are **cumulative** factors keyed by year index — the previous per-year loop inflated LCC 10×.
- EC-01 §6: water is **priced** on SATURATED-EXIT for both designs, but allocation limits checked in the declared formulation (`EVAP_OVERRIDE` hook added).
- Tower capability must be ≥ 0, so the scheduled offset must at least equal the achieved approach.
- `Hours` column now sums to exactly 8760 after rounding.

**Margins** — structural capacity governs all three plants: CUP 0.0278, ANNEX 0.0591, LAB 0.0741. All six margins positive at every plant.

**Verified in output**: 4 closed LWPOLYLINEs per DXF inside the M-401 Rev C zone with 25 ft OAI separation; per-cell flow ≥ 675 gpm and WFR 0.789–0.887 everywhere; component energies sum to plant energy within 0.011%; evaporate+drift+blowdown = makeup; COC ≤ allowable at design CWR; peak demand below MCC spare (451.6/528, 521.5/590, 549.9/641.1 kW); 180 off-design rows, no blanks.

**Register** — 58 constraints across 6 required columns, citing only adopted authority (no superseded/cancelled document as authority).

**Honest caveat**: CUP and LAB have small *negative* net savings. With the corrected EC-01 basic design (3 cells, 3,150 gpm less pumping) no compliant design beats it — redundancy plus the 3,000/3,195 gpm scheduled flow force a fourth cell in both. I swept COC 4.0–5.0, both materials, DE-2/DE-3, every admissible model and floor/offset, and these are the highest-net-savings compliant designs; CUP misses by 0.08% of LCC.