`output/submission.zip` is complete — five files, no enclosing folder, all structurally validated against the templates.

## Summary

**Delivered:** `/filesystem/final_batch4__structural_task6_seismic_diaphragm_shear__blind/output/submission.zip`

### Key engineering decisions

**SFRS:** Intermediate precast concrete shear walls, R=4.0, Ω₀=2.5, Cd=4.0 (ACI 318-19 18.5 / 2024 IBC). Ordinary precast is barred in SDC D; special precast would cost $31,780 more in detailing premium and $1,240/connector for the only 18.5.2-qualified connector without moving a single deck zone, tie-down or anchor down a mark.

**Seismic basis:** RC III, Ie=1.25, Site Class D, SDS=0.44, SD1=0.24, SDC D, Ta=0.243s, Cs=0.1375, W=2270.5k, **V=312.2k**.

### Corrections made to the inherited analysis
- **Stage A verified exactly** against DAP-2 Appendix A: found and fixed a feet/inch unit error (panel flexibilities need inches, θ lever `Li/2` in inches) → reproduces kseg=1279.4, j1=0.2630, j2=0.2527, N1=0.2630, and isolated kseg=769.2.
- **As-built geometry rebuilt** from ERL-2026-08: walls are isolated full-height piers, not pierced runs. EY-1 is 44 ft (widened on site, FC-018), D-3 15.5 ft, D-4 at 109.5 ft, L-2 recast to 16 ft.
- **Diaphragm method corrected**: SDC-02 §5 states the §12.10 Exception applies to *precast* diaphragms — Building B's roof is steel deck, so §12.10.1/12.10.2 traditional applies, enveloped per DAP-2 §6.3.
- **Deck comparison fixed**: demand is strength-level, so capacity is φSn = 0.60·Sn (P1=333 plf, not 555).
- **A′ = 1740 kip/in** per DAP-2 §4 (was 33600).

### Results
- Deck zones: P2–P4, peak 837 plf vs 852 plf capacity
- Chords/collectors: C1 (52.0 kip demand, 128.7 cap)
- Wall anchors: WA1 @ 8 ft; tie-downs BA1–BA3 sized per pier
- **Installed cost $158,094 vs $395,000 cap**

### Files
| File | Content |
|---|---|
| `design_record.json` | All template keys; S01–S12 cases, 8 documented conflicts |
| `diaphragm_plan.dxf` | Two plans, 396 entities, all 7 required layers defined *and* populated |
| `seismic_calculations.xlsx` | 6 sheets, headers matching template exactly |
| `constraint_register.xlsx` | 96 rows (83 hard) across all governing documents; superseded docs (GEO-2019-118, SM-2019-04, ASCE7-16 PARCEL4B, A-101 Rev 1) registered as *not used* |
| `design_basis.md` | SFRS justification, 7 conflict resolutions, per-wall governing check, 8 rejected alternatives, cost table |

The cost is deliberately not minimized to the last dollar — the zone ambiguities that remain (whether the flexible-idealisation reaction should be applied to whole zones or only the zone adjoining the wall) are resolved on the conservative side, since the scoring forfeits all cost credit on a capacity violation.