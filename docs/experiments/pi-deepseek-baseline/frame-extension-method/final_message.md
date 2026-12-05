The package is complete and validated. Final state:

## Delivered — `output/submission.zip`

| file | contents |
|---|---|
| `construction_sequence.csv` | all **294 issued activities** (42 zone-lifts × 7 types), issued durations, `finish = start + duration`, days from 0, crew, crane hours, workspace volume; programme spans **day 0–100** |
| `stability_check.csv` | 42 rows, `temporary_bracing`, demand vs XB-1 capacity, all `pass` |
| `occupancy_report.csv` | 42 rows, days/totals recomputed from the declared sequence (crane within 0.02 h) |
| `temporary_works.json` | 42 zone-lift designs: SP-16 @ 3.5 ft (72–108 posts, 18–24 % capacity reserve), RS-16 reshore @ 8 ft installed at strike and removed at 28 days, SF-3/SF-5/SF-7 scaffold with ties, planks, guardrails, mud sills/bearing, XB-1 bracing, crane stand/radius/Table A demarcation, priced components — plus LivingBIM attribution |
| `constraint_register.csv` | **146** requirements across TWP-09 rev C, its parameter schedule, 1926.451/.703/.250/.34/.1408/.450 and the catalogue values |
| `method_note.md` | 1 484 words: TWP-09 rev C governs (rev B superseded and why), early-strike + reshore method, per-zone shoring/duty/bracing/crane constraint, and the margins (10 % post reserve, one spare gang, crane/laydown tight, yard headroom) |

Key decisions: steering points — SP-16 is the only post reaching 13.826 ft; early striking (7 d M40 / 4 d M50) is only legal with reshoring, which is performed; L4 uses SF-7 (3 ft base would need two tie intervals); every scaffold is tied and guarded at 42 in with a 12 in front edge; crane Option (3) with a 144 ft demarcated radius leaving 11 ft to the 34.5 kV line. The sequence is the lowest-price feasible programme found (one zone-lift at a time per zone, core limit, crane 9.96/10 h, 7/8 gangs, 3 592/3 600 sf shoring stock, 108/120 ft scaffold face, 16/16 laydown).