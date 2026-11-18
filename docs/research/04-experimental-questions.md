# Experimental questions and measurement boundaries

This is a research-derived discussion agenda. It does not authorize paid runs,
choose a provider, or prescribe a new architecture. Preserve the original
baseline and compare changes under matched conditions.

## Questions for each experiment

| Experiment | Main hypothesis | Useful comparisons | Evidence against the proposal |
| --- | --- | --- | --- |
| Context and input/output map | The agent misses fewer required sources and deliverables | Starter, flat catalog, catalog with explicit cross-source links and output traceability | Mapping increases cost or omissions; graph offers no gain over the catalog |
| PDF reading | Selective extraction and visual reading recover more critical evidence | Existing behavior, native text, structured parsing, targeted visual or combined reading | More readable output contains equally many wrong numbers or associations |
| Tools and independent verification | Executable work and evidence-backed checks reduce engineering errors | Existing shell use, explicit executable calculations, calculations with checks; unsupported versus evidence-backed review | Review preserves shared errors, adds regressions, or costs more than an equal-budget alternative |

## Establish compatibility before measuring a model

Confirm the actual model and provider, context and output limits, tool calling,
image support, and image transport through the adapter. Path's current
`harness.py` uses text-only `UNKNOWN_MODEL` defaults for unrecognized models.
A failed image comparison through a text-only configuration does not measure
the model's vision capability.

If an adapter correction is required, apply the same compatibility configuration
to all compared variants, label it explicitly, and preserve the untouched
starter separately. Do not attribute a compatibility fix to PDF parsing or graphs.

## Stage the comparisons to control cost

1. Record one valid baseline configuration and a small representative task suite.
2. Use a small page/fact diagnostic set for PDF and source-location errors.
3. Compare baseline with each single experiment under the same conditions.
4. Combine promising changes and measure the resulting system.
5. Add pairwise or full-factorial combinations only when needed to explain an
   interaction or regression. A combined gain cannot automatically be assigned
   to one component.
6. Evaluate the selected configuration on reserved public tasks before opening
   and tuning against their results. A public holdout is an imperfect proxy for
   hidden transfer, especially if prior development already used those tasks.
7. Run the broader public suite and repeat unstable or decision-critical cases
   when budget and authorization permit.

Candidate diagnostic coverage includes estimate reconciliation, drawing-based
takeoff, numerical/economic design, and prose/geometry work. Specific public
tasks and run counts remain undecided; these notes do not claim any environment
is cheap or lightweight before it has been measured.

## Record more than mean score

| Measurement | Definition or question |
| --- | --- |
| Official task score | Actual result from the task grader; keep the judge and grading version fixed |
| First material error | Earliest wrong source selection, extraction, inference, calculation, or export affecting the result |
| Evidence coverage | How many human-identified applicable requirements have a valid source and output link? |
| Extraction correctness | Are important values, signs, units, table associations, and visual references correct? |
| Completion | Are required artifacts present at the correct paths and readable? Semantic correctness is separate |
| Verification coverage | Which applicable properties did a checker actually test? What remains unchecked? |
| Repair transitions | Wrong-to-right repairs and right-to-wrong regressions after review |
| Efficiency | Input/output/cache tokens, model calls, retries, preprocessing time, total wall time |
| Resource fit | Peak RAM, CPU usage, temporary disk, model/package size, and cold start under evaluation limits |
| Robustness | Per-task and per-discipline results, repeated-run variation, and changes on reserved tasks |

Document graph-building, parsing, and verification costs even if they run before
the main solving loop. Free API access means the experimental invoice may be
zero; it does not establish zero Stage 2 evaluation cost.

## Prevent common confounds

- Keep model, endpoint, reasoning settings, dataset revision, judge, and total
  time/token ceilings matched where the comparison requires them.
- Preserve individual task results. A mean gain can hide a serious regression
  or a narrow improvement concentrated in one task family.
- Judge substitutions are separate experimental conditions. Do not label local
  scores from a different judge as exact official benchmark scores.
- Count agent repair calls and alternate-candidate calls under the same total
  budget. Improvements after more attempts are not automatically method gains.
- Reuse an offline, human-audited diagnostic set for measurement; do not feed its
  answer labels into the solving agent.
- Validate checkers on both correct and intentionally incorrect small examples.
  A checker passing its author's own output is weak evidence.
- Include an unchanged comparison in later batches when provider drift, rate
  limits, or model revisions might explain the difference.

## Keep development evidence separate from solver inputs

Public graders may support offline development analysis, but must not be read
or used by the solving harness. Expected-output mapping must come from the task
instruction and permitted workspace documents, not hidden schemas mined from
grader code. A code-based checker should test specified properties rather than
recognize task IDs or saved answers.

Use general procedures across task families. Never retain hidden-task files or
cross-task answer memory. The official constraints and declared-model endpoint
remain authoritative; papers using search, hosted OCR, multiple models, or an
oracle are research references, not automatic permission for those mechanisms.

## Current state

Research notes only. No baseline, API call, judge call, parser installation,
resource benchmark, or experiment run was performed to create this pack. Runtime,
dependency, configuration, and inherited artifact files are unchanged.
