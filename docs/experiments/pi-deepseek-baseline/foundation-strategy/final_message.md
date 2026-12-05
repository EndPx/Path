`submission.zip` is complete, valid, and contains exactly the six required files at the archive root.

**Delivered** — `/filesystem/dc_structural__foundation_strategy__blind/output/submission.zip`

| File | Content |
|---|---|
| `foundation_geometry.json` | 6 pads × 6 foundations, BIM-compliant (3-in dims, integer pier depth, no nulls, padding-level bearing depth, W1 carries `sliding_fs`/`eccentricity_in`/`uplift_fs`) |
| `ground_improvement_plan.json` | 3 rigs / $167,500 mobilisation+testing, per-pad stiffness modulus, treatment depth, pier LF |
| `foundation_schedule.xlsx` | 36 rows on the owner template; verified 0 mismatches with the parameter file |
| `foundation_feasibility_matrix.md` | demand, bearing, settlement, ADL, shear-wall stability, governing constraint, SPREAD-vs-IMPROVED cost per pad |
| `constraint_register.xlsx` | 102 rows — exactly 96 live criteria in rows 1–96, 6 set-aside flags at 97–102 |
| `design_basis.md` | opens with fenced JSON (frost data, per-pad decisions, campus totals, 10 rejected criteria), then 10 narrative sections |

**Design outcome:** mixed package — 5 pads on rammed-aggregate-pier-improved spread footings at 30 in (frost depth, piers driven through Stratum I into Stratum II), and CR-P5 on conventional spread footings at 72 in bearing in Stratum II, where Stratum I is only 5.5 ft thick and the rig mobilisation cannot pay back. Campus total **$554,098.93** against a spread-only alternative of $2.43 M.

**Late corrections worth noting:** I found my pier-layout routine was producing area replacement ratios up to 1.60 (piers larger than the footing) because the search walked spacing the wrong way. After fixing it, Ra falls in 0.14–0.35 — and enforcing FHWA GEC 13's minimum recommended Ra of 0.33 (a real, live clause I had written into the design basis but not into the solver) moved CR-P5 from improved to spread, which is why the package is now mixed rather than all-improved. I also corrected the governing-constraint logic, which had been comparing average contact pressure against allowable on improved footings where the matrix pressure is the correct comparison, and fixed understated settlement figures in both narratives (shallow spread footings actually settle 1–14 in, not 1.7–4 in).