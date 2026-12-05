Substantial guide text retained (27k words in 26 32 15, 16k in 26 20 00). Deliverable complete.

## Summary

Delivered `/filesystem/final_batch4__electrical_task8_electrical_specs__blind/output/submission.zip` (383 KB) containing:

**`specs/` — six Division 26 sections**, each tailored from its UFGS guide spec (guide text retained, only out-of-scope/prohibited content deleted):

| Section | Title | Paras |
|---|---|---|
| 26 05 73 | POWER SYSTEM STUDIES | 139 |
| 26 20 00 | INTERIOR DISTRIBUTION SYSTEM | 999 |
| 26 24 13 | SWITCHBOARDS | 499 |
| 26 32 15 | ENGINE-GENERATOR SET, STATIONARY (STANDBY) | 1209 |
| 26 36 23 | AUTOMATIC TRANSFER SWITCHES | 330 |
| 26 51 00 | INTERIOR LIGHTING | 585 |

Each verified for: `SECTION nn nn nn` + exact SOW 3.9 title + date line; the three PARTs in order; **zero** Word autonumbering (`<w:numPr>` count = 0 — all markers `1.1`, `a.`, `(1)`, `(a)` are literal typed text); `-- End of Section --` as the final paragraph; valid `.docx` package parts.

**`design_basis.xlsx`** — 7 sheets, 109 rows total: `Sections` (6), `Feeders` (17), `ShortCircuit` (11), `Photometric` (36), `StepLoad` (3), `Register` (36), `Findings` (18). No blank required cells.

**Key engineering work:**
- Feeders designed from IFC Rev C geometry + CDS-7/RDS-1: all 17 satisfy ampacity, ≤40 % fill, and IES-26 4.7 voltage drop (2 % for Article 700 feeders).
- Short-circuit one-line calc using DD-03 1000 kVA transformer and SCB-01 method incl. 4×FLA motor contribution → 10 buses rated at the next standard rating.
- Photometric calc (IES LM-63 parsing, LLF 0.81, cavity-reflectance, 1-ft grid) → building LPD **0.279 W/ft²**; four spaces re-laid-out where the model's quantity failed.
- 3-step generator load-acceptance sequence: max dip **9.14 %** (limit 15 %), recovery **1.33 s** (limit 3 s) on the 150 kW set.

**SOW compliance:** all bracketed options resolved (zero `[`/`_____` remain), all designer NOTE text deleted, cross-references redirected to project-manual sections only with exact titles (26 05 48 / 26 08 00 / 26 41 00 / 26 56 00 retained), Contractor photometric plans removed per SOW 3.2, and out-of-scope systems (busway, tray, aluminum, MC/AC, 400 Hz, hazardous locations, paralleling) deleted.

**Findings** records 18 defects corrected in place, including the stale `H2A-REVB` IFC route (455 ft vs 91 ft), the undersized `LE1` raceway (1.25″ → 1.5″), the E-701 `LP1A` source inconsistency, the four superseded revisions (E-601 Rev B, OPR Rev A, UP-4410 Rev 1, SCB-01 Table 2), and the sixteen guide-spec/drawing defects resolved during tailoring.