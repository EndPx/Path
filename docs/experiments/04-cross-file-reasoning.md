# EXP 4 — Cross-file document reasoning

Implementation plan · 19 November 2026

Can Pi resolve a missing interpretation by following evidence across files, returning to the original object, and updating dependent deliverables? This is one experiment combining document dependency graphs, iterative retrieval and multi-hop document reasoning.

## Tiers describe prerequisites

| Provisional tier | Example role in the decision |
| --- | --- |
| Tier 1 | A master legend defines a symbol. An equipment schedule supplies a specification on a separate branch. |
| Tier 2 | A region on a device plan depends on the applicable legend to interpret the symbol and its position. |
| Tier 3 | An installation detail combines the plan's location with the specification from the schedule. A takeoff or BOM can use that interpretation. |

For this example, the evidence flows from **legend → plan → detail**, and independently from **schedule → detail**. An agent can open the detail first to discover its prerequisites. Tiers depend on the question and can change. Folder depth, reading order and iteration number each describe something different. Track the relation at file, sheet, page, table, symbol or region level as needed. Allow branches and cycles.

## Repeat the map–read–update loop

1. **Iteration 1: orient.** Inventory all inputs and assign an initial status to each. Identify candidate foundational sources and note specific uncertainties from the initial read. For example, record the exact region of symbol X whose definition is missing from the local legend.
2. **Iteration 2: resolve a blocking question.** Follow a relevant reference to a candidate definition. Check its object, location, scope, discipline and revision, then return to the original plan region. Record the evidence location and revised interpretation. If the definition leaves the device type open, add the schedule as a new dependency.
3. **Iteration 3 and later: follow branches and revisit consequences.** Use the remaining questions to choose the next read. If a governing addendum changes the interpretation for one area, update the map and revisit affected takeoff or BOM rows. Keep the previous and updated interpretation distinguishable. One iteration may traverse several tiers.
4. **Stop with an explicit outcome.** Close a question when the material evidence is sufficient. Where conflicting sources, an exhausted budget or repeated reads yield no further progress, keep the unresolved question, both relevant references and its affected output. A cycle needs a new question or new evidence to justify another pass.

Possible statuses include uninspected, relevant, needs a reference, sufficiently understood for this task, conflicting, inaccessible and outside scope. Each input receives a status. Deep reading is prioritized by its potential effect on the requested work. Establish the applicability of local and master legends from the sources.

## Diagnostic and full-task comparison

### Implemented capability

The branch implements `dependency_map` as task-local state in the Pi process. A shallow inventory starts with uninspected project files. Pi records file and region status, provisional tiers, evidence, and prerequisite links after each reading round. Revisions mark directly and transitively affected outputs for review, including when links form cycles. The workflow stops on sufficient evidence, no progress, or the configured eight-round cap. The tool exposes unresolved items and pending output reviews. Pi can still access project documents and assemble the final deliverable.

### Comparison plan

Compare **starter Pi** with **starter Pi + EXP 4** using a minimal per-task dependency map. Both can read files freely with the same model, reader and budget. Later compare EXP 1 alone with EXP 1 + EXP 4 to measure the effect of the iterative policy on a shared catalog.

Choose a human-verified cross-file symbol from `data-hall-device-takeoff` and a control resolved on one sheet. Use `cooling-water-flush-plan` and `eor-review-corrections` to test the same workflow on references across revisions and packages. Additional cases can cover branching references, a scoped revision, or missing evidence. Keep diagnostic answers outside the solver. Measure valid references found, correct application to the original object, impact on downstream rows, unresolved conflicts and new errors, along with reads, iterations, cost and runtime. Symbol X is illustrative.

## Research basis

| Source | Finding or practice | Path design decision |
| --- | --- | --- |
| [IRCoT](https://arxiv.org/html/2212.10509) | Later retrieval uses what the agent has already established. New evidence can change the next reasoning step. | Let an unresolved question at a specific region drive the next file read, then return to that region. |
| [Iter-RetGen, §4.5](https://arxiv.org/html/2305.15294#S4.SS5) | Prior responses guide later retrieval. Its QA results vary by iteration count, with the largest improvement typically coming from the second iteration. | Revisit the evidence map on each material update. Track continued progress and stop when evidence suffices, progress stalls, or the task budget is exhausted. |
| [Asai et al., Learning to Retrieve Reasoning Paths](https://arxiv.org/html/1911.10470) | Graph edges help retrieval follow related evidence that shares few keywords with the original question. | Record explicit prerequisite and supersession links in the task-local map. A legend or addendum can serve multiple downstream regions. |
| [AEC-Bench](https://arxiv.org/html/2603.29199) | The benchmark evaluates cross-sheet references, callout grounding, and consistency between specifications and drawings as distinct tasks. | Score reference discovery, correct application to the original object, and updates to downstream deliverables separately. |

## Evidence to collect

The sources motivate retrieval and evidence tracing. Path implements provisional tiers and updates them from readings within the current task. For the first comparison, trace one reference from the original object through the applicable source and into the affected output row. Include a single-sheet control to measure the overhead when cross-file lookup adds no information. Keep the human-verified references outside the solver. Record iteration count, unresolved conflicts, and cost. A PLE score improvement still needs a matched run.
