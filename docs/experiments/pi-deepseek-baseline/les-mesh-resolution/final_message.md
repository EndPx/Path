Delivered: **`/filesystem/CFDME-2025-041_resolution_note_revA.docx`** — 7 pages, addressed to Marguerite as a peer-review record, unstamped, built entirely from file-server material (no new solves).

What it says:

**The index.** For the result rev B rests on (fine-grid §5.4, T_peak ≈ 1461 K, U_z,peak ≈ 12.4 m/s), **D*/dx ≈ 7.5** — D* = 3.76 m from a 30.1 MW source over a 3.0 m front segment, dx = 0.5 m background. Recomputed from first principles: 3.74 m / 0.5 m = 7.48. **Band 5–10 met** (QA Verification Standard rev 3 §5.1). The 5.4 m Byram flame length is a separate scale from D* and isn't a discrepancy.

**What the acceptance rests on — and the decisions.** The only evidence is the fluid-only three-grid assessment (D*/dx = 7.52, Pope 84%, "PASS"). Three qualifications: the study has **no conjugate solid regions** (11,196,000 fluid cells vs 11,214,862 for the "production" mesh — not enough cells to resolve a 50 mm leaf or 25 mm tie embedment); D* is computed from the nominal 30.1 MW while no case on file applied that Q (the 1461 K run has no solve log); and the one archived solve log is a **steady RAS kEpsilon SIMPLE run to iteration 800** with loosened residual controls, which cannot carry D*/dx evidence. Hence three decisions flagged for Marguerite: D-1 scope of the D*/dx claim, D-2 probe basis of the Pope fraction, D-3 whether to restructure §6 now or at Sprint 2.

**Resolved-energy region.** Not strictly inside it — the probe sits at 0.75·D* = 2.82 m, near the top of the plume's own length scale, and is a single point, not a regions average; nothing is reported at the exposed face or in the cavity. The t = 40 s figure is a snapshot, not the 20-cycle average §5.3 claims.

**Ambient values.** Not the site's: 293.15 K / 1.204 kg/m³ is a 20 °C sea-level reference (ρ∞·T∞ ≈ 101,400 Pa), against a site envelope of 35–42 °C. At site conditions (≈1.06 kg/m³, 313.15 K) D* becomes ≈3.94 m and D*/dx ≈ 7.9 — still in band, so the error doesn't threaten the item.

**Closure.** No, not as written. §9 lists the four steps that would close it before 11/07 (two reviewer decisions, two document corrections, and the Sprint 2 production-mesh evidence already scheduled for 10/20). A defects table (§7) records eight findings, and §8 keeps validation (item 6, E119: E = −12 min vs ±12 criterion, ±9 u_val) and the units item out of this note's scope.