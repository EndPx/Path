# EXP 1 — Context engineering

Implementation plan · 19 November 2026

Can Pi deliver more complete engineering work when it keeps a small, task-local input catalog and output checklist?

## First implementation

1. Read the task instruction and record the required destination, format, named archive members and requested content. Keep an unknown field open until a permitted source establishes it.
2. Inventory the task inputs through Pi's existing file tools. Record a path, type and provisional purpose. A document name is a navigation clue. Confirm its role when the agent reads it.
3. Keep working notes in per-task scratch space, outside the deliverables. Update individual entries as the agent works. For decisions that affect the output, record the source page, sheet, cell or clause and point to the corresponding output section. Expose the entries relevant to the current operation.
4. Before completion, reconcile the checklist with the actual output paths and sections. Record missing evidence and unresolved revisions. Track “represented in the deliverable” separately from “verified by a check”.

A small example is a schedule entry that points back to the applicable predecessor record. If the agent discovers a superseded programme, retain its revision status and the evidence for using the replacement. More detailed scope, phase and conflict tracking is an optional follow-up when failures justify it.

## Diagnostic and full-task comparison

Prepare a miniature project with a current source, an older revision and a required deliverable that is initially missing. Check whether a reviewer can follow the agent's decision back to the right source and identify the outstanding output.

Compare the unchanged Flash starter with the same starter plus the catalog/checklist on `cooling-water-flush-plan`, `eor-review-corrections` and `foundation-strategy`. Count omitted applicable requirements, missing deliverables and incorrect source selections against a human-audited list kept outside the solver. Include catalog creation in token and runtime totals. If omissions persist, compare adding explicit requirement–evidence–output links against the catalog alone.

## Research basis

[Anthropic on just-in-time context](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) motivates selective reading. [ACE](https://arxiv.org/html/2510.04618v3) motivates incremental updates. The [NASA requirements matrix](https://www.nasa.gov/reference/system-engineering-handbook-appendix/) provides a precedent for mapping each requirement to its source and planned verification.
