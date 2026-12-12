# EXP 4 — Cross-file document reasoning

Implementation plan · 19 November 2026

Can Pi resolve a missing interpretation by following evidence across files, returning to the original object, and updating dependent deliverables? This is one experiment combining document dependency graphs, iterative retrieval and multi-hop document reasoning.

## Getting started

Use an Ubuntu VPS or Linux machine with Docker and uv. From an empty working directory, clone the evaluator beside the two Path checkouts. Authenticate to GitHub if your account needs it.

```bash
git clone --branch template/pi-opus --single-branch https://github.com/EndPx/Path.git starter
git clone --branch exp/04-cross-file-reasoning --single-branch https://github.com/EndPx/Path.git experiment
git clone https://github.com/google-research/ple.git ple
git -C ple checkout --detach 8320f0402fdca9f42476607f72bcfd5271cd50c9
uv tool install harbor==0.20.0 --with websockets
```

Set the same model and provider in both local copies of `submission.yaml`. The template defaults to Opus 5.5. For a direct Flash pilot with a billing-enabled AI Studio project, use `model_api: gemini/gemini-3.8-flash` and supply `GEMINI_API_KEY`. A `google-cloud/` declaration instead uses the PLE model proxy. Keep model credentials and `HF_TOKEN` in a private, owner-readable `path-pilot.env` file alongside `ple/`, `starter/`, and `experiment/`. You can use Hugging Face CLI login in place of `HF_TOKEN`. If the required credentials are already configured in the shell, omit `--env-file`. See the [model guide](https://github.com/google-research/ple/blob/8320f0402fdca9f42476607f72bcfd5271cd50c9/docs/models.md) for other providers. Use an endpoint whose data terms fit the dev set.

Start with `data-hall-device-takeoff`. It uses an automated grader. Its task container requests 4 CPUs and 8 GiB RAM, so account for the separate serve and egress containers when checking available VPS resources. Use the same dataset revision, reasoning settings, and resource limits in both runs.

```bash
cd ple
uv run python -m kit validate ../starter
uv run python -m kit validate ../experiment
run_tag=$(date -u +%Y%m%dT%H%M%SZ)
uv run python eval/run.py ../starter --env-file ../path-pilot.env \
  --tasks data-hall-device-takeoff --trials 1 --attempts 1 --no-export \
  --out "runs/exp04-starter-$run_tag"
uv run python eval/run.py ../experiment --env-file ../path-pilot.env \
  --tasks data-hall-device-takeoff --trials 1 --attempts 1 --no-export \
  --out "runs/exp04-experiment-$run_tag"
```

Validation checks configuration without calling a model. The scored commands may incur model charges. Use the same recorded model and dataset revision when comparing results. Open each run's `results.json` for score, runtime, and token usage, and its local trajectory and artifacts to see what changed. `--no-export` keeps the run outputs outside the entry. [Evaluator guide](https://github.com/google-research/ple/blob/8320f0402fdca9f42476607f72bcfd5271cd50c9/eval/README.md#run-the-dev-set)

Follow one reference from its drawing region to the governing legend or schedule and then to the final takeoff row. Inspect `dependency_map` for the evidence link, the revision if applicable, and any output still pending review.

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

The combined branch records the EXP 1 intake first. Working notes list source contents and deliverable targets. Binding requirements have separate rows. EXP 4 then records a provisional Tier 1–4 with evidence or a `needs_reference` question for each listed working source. Other inputs remain in the catalog and can be inspected later. During intake, file and drawing readers remain available. Shell work is instructed to stay at inspection, while direct write, solver execution and verification tools wait until intake is recorded.

The branch stores `dependency_map` in private scratch for the current task and reloads it before registering tools in a new Pi process. The snapshot includes the inventory, regions, tiers, links, revisions, pending and completed output reviews, round count and stop reason. Revisions mark affected outputs for review through prerequisite links, including when references form cycles. A synthetic Pi run resets during partial intake and again during execution. It verifies that the intake gate still blocks a write while a source remains unclassified and that the requirement, dependency, and open question remain available after the second reset.

### Investigate a reference in a focused context

1. `investigate_reference` takes one open `node_id` and up to three exact paths from the task inventory. Candidates can specify a PDF page or crop and a starting line in text. Path uses the existing read-only file or document tool to obtain bounded excerpts or views. One call to the active model receives a separate system prompt and those sources, without the main conversation or any callable tools. A resolved text finding must contain a quote from its selected excerpt. An image view requires a model that accepts image input.
2. `dependency_map inspect` exposes the saved proposal under `pending_investigations`. The proposal and its ID survive an EoCC reset. Review the scope, revision and evidence before applying it.
3. `record_findings` takes the saved `investigation_id` and an origin tier if required. It adds the evidence region and a prerequisite link when resolved, and marks dependent output reviews as pending. Unresolved or conflicting results keep the question open. Recording is idempotent and a changed question requires a fresh investigation.

Each investigation uses at most one extra model call, and its token usage is reported separately. The task-local snapshot stores the finding and its source pointers. The agent continues to use `inspect`, `record`, and `finish` for regular map work. This runtime adaptation borrows the focused-subtask and result-return pattern. It uses the existing model without training a FoldGRPO policy. [Context Folding paper](https://proceedings.mlr.press/v306/sun26x.html) · [FoldAgent runtime](https://github.com/sunnweiwei/FoldAgent/blob/main/agents/fold_agent.py)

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


### Menautkan bukti ke file hasil

Pada baseline Division 26, ZIP bisa dibaca dan register hanya memuat sebagian persyaratan keras. EXP 4 sekarang menandai output yang menyerap sebuah keputusan sebagai perlu diperiksa sejak rujukannya dicatat. Sebelum menutup peninjauan, agent mencatat lokasi spesifik di hasil yang sudah disimpan dan ID evidence yang mendukungnya. Perubahan bukti, lokasi sumber, scope, atau revisi membuka kembali peninjauan terkait. Tool menyimpan lokasi yang dilaporkan agent. Pemeriksaan isi tetap dilakukan saat membuka file hasil.

Mulailah dari satu keputusan lintas file. Ukur apakah rujukan ditemukan, berlaku pada objek yang dimaksud, lalu muncul di clause atau register final. Penelusuran iteratif mengikuti pertanyaan yang belum terjawab. Pemeriksaan output mengadaptasi temuan AEC-Bench tentang perbedaan menemukan rujukan dan menerapkannya. [IRCoT](https://aclanthology.org/2023.acl-long.557/) · [AEC-Bench](https://arxiv.org/html/2603.29199)
