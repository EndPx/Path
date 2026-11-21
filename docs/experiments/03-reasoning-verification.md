# EXP 3 — Reasoning and verification

Implementation plan · 19 November 2026

Can feedback about an identifiable engineering error improve the candidate and the file eventually delivered?

## First implementation

1. Use the starter's existing shell for an executable calculation or schedule. Keep the input quantities, units, assumptions and candidate in task-local working space.
2. Check a property derived from the permitted task instruction or original input. The first diagnostic targets a finish-to-start relationship. Read the relevant predecessor independently of the candidate generator's intermediate list. Compare the candidate start and finish times on the same time basis.
3. Report the failing rule, source, output location and observed values. For example, B starts at 13:00 while its required predecessor A finishes at 14:00. Give the agent one proposed repair opportunity in the first comparison, then check affected activities again. Keep the initial candidate for public-run analysis.
4. Reopen the final file at the required submission path. For an archive, read the actual CSV inside it and apply the same check. Record which properties passed, failed or still need assessment. A precedence check only covers the tested scheduling rule.

Implement reusable checks for properties present in permitted inputs. The public grader and committed reference outputs are for evaluator-side analysis. The solver never consumes either.

## Diagnostic and full-task comparison

### Implemented capability

The branch implements `verify_table` for CSV and XLSX files, including exact members inside a ZIP. It reopens the requested file through the relay and checks either numeric finish-to-start dependencies from a separate source table or a decimal sum against a source-derived total and tolerance. It reports source, output location and actual versus required values. Workbook values are read from saved cells. Missing formula caches are reported as unchecked when a required value cannot be parsed. Pi uses the existing shell for calculation and the verifier for candidate and final-file checks. Geometry and other engineering verification still require task-derived checks.

### Comparison plan

Use three small fixtures: a valid schedule, a predecessor violation and a corrected schedule with a stale CSV in its final ZIP. Verify that the check accepts the first, localizes the second and detects the discrepancy in the third.

Compare the starter with a source-backed check on `mv-conveyance-study`, `roof-deck-design` and `data-hall-mep-routing`. Use the scheduling fixtures to test the verification workflow and select an applicable property for each public task from its instructions and baseline output. Examples include workbook totals or units, consistency across deliverables, and routing geometry. If the baseline already executes the arithmetic, start by measuring the extra value of checking. Track repairs, new regressions, final-artifact correctness, tokens and runtime.

## Research basis

[PAL](https://arxiv.org/html/2211.10435v2) studies interpreter execution. [Program of Thoughts](https://arxiv.org/html/2211.12588v4) distinguishes incorrect values from incorrect logic. [LLM-Modulo](https://arxiv.org/html/2411.14484v1) compares forms of constraint feedback. Its benchmark-provided critics differ from checks Path must derive from allowed inputs.
