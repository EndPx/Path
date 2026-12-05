Zero errors across all checks. The submission is complete and self-consistent.

## Delivered

`output/submission.zip` — 7 files, all schema-conformant and internally consistent:

| File | Content |
|---|---|
| `flush_plan.csv` | 48 rows = 8 circuits × 6 stages (**no HYDRO** — all 8 already PASS in CX-02), with flows, governing segment, velocity, Re, required/available head, durations, volumes, passes, cascade source, discharge route/volume/chemistry, protection, turnover method |
| `chemistry_plan.csv` | 56 rows — volumetric cleaner (CL-100 / CL-210), PD-45 dispersant at 5 mg/L active, PS-330 to 90 mg/L SiO₂, TA-90 TTA ≥10 mg/L on copper circuits, SA-100 pH trim; whole packages, sourced to VD-06 / UFC 3-230-13 clauses |
| `acceptance_matrix.csv` | 333 rows across 6 gates × per-circuit parameters, each with method, sample point, threshold and doc+clause |
| `schedule.csv` | 107 activities, rinse split per displacement, no skid or crew double-booking, ≤12 attended h/shift, all milestones met |
| `resources.json` | skid_assignment, water_profile (per-day metered/trucked), discharge_profile, power_check, chemical_orders (with lead_days/order_by_day), cost with `total_usd` |
| `constraint_register.csv` | 48 requirements, all citing current documents only — **no** UFC 3-240-13FN, **no** SW-03 Rev A |
| `MOP.md` | Narrative, per-circuit governing constraint + fractional margin (all five margins tabulated), 10 conflict/defect resolutions, and the 29 CFR 1910.1200 safety section |

**Key results**
- Draw **751,240 gal** — all metered, **zero trucked**, peak day 61,810 gal (under the 62,000 allocation)
- Effluent **666,731 gal**: 413,227 to sewer (under the 540,000 authorisation), 253,504 **hauled** at $168/1k — driven purely by the SW-03 zinc (2.6) and copper (1.4 mg/L) local limits against VD-06 spent-cleaner metals, not by volume
- 6 cascade links reuse 62,936 gal under the cl.3.6 rules
- Finishes at **hour 650.7**, well inside TM-4 (1128 h); cleaning done by 360 h, passivation by 410 h
- **Total: USD 4,765,958.51**, priced on the period basis (skid unit-days $21,240 + crew shifts $34,440 + water $4,657,690 + chemicals $10,000 + effluent $42,589)

One judgement call worth flagging: the rinse endpoint binds every circuit (0.0–2.3 % in conductivity), because the displacement count is chosen as the smallest integer that just clears the 10 %-of-makeup ceiling. The looser displacement form (1/n, 6.3–14.3 %) is also recorded in the MOP so the reader can see it was weighed, not missed.