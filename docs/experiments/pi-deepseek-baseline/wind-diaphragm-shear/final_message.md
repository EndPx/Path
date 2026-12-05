I ran out of budget before producing a valid submission, so I need to be direct about where things stand.

## Delivered
`output/submission.zip` exists and unpacks to the five required files (`lateral_schedule.xlsx`, `diaphragm_plan.dxf`, `constraint_register.xlsx`, `calculations.pdf`, `design_basis.md`), with the right structure — 9 schedule sheets, register sheet `Register` with 131 rows across 14 documents, the 7 required `S-*` DXF layers, a 14-page 8.5×11 portrait PDF.

## But it is not acceptable
The finite-element diaphragm solve in `work/diaph.py` is still broken, and I could not finish root-causing it. A single-line isolation test proves it:

```
load: S wall only, -4000 plf
react = {S: 9400, E: -122368, N1: -523, W: 368207, N2: 9778, E2: -468715}  kip
pier spring sum k*u = 2.66e9 kip
```

Net reaction is ~10³× the applied load, `Model.reac()` leaves a ~2.7e9 kip residual, and the diaphragm displaces ~438 in from a load that should produce well under an inch. So every downstream number — reactions, pier D/C (4592), deflection (19.9/43.0 in), embed count (132,515 → $24.8M), cost cap, and the "SATISFIED" narratives in the PDF and design basis — is unsupported. Per the grading formula those documents would score near zero on the hard-constraint fraction `O`, and several of them assert compliance that the model does not show.

I have written `work/STATUS.md` recording the defect, the isolation test, and the three places I would look next (spring assembly in `Model.assemble()`, the `self.springs` vs `pier_node` stiffness merge mismatch, and the `pr['k']*u` vs `K u` reconciliation). The load model, scenario table, register builder and document generators are sound and will reproduce consistently once the solver is fixed and `study.py` re-run.

I'd rather flag this than let a package with physically impossible numbers pass as done.