# EXP 1 — Context engineering

Implementation plan · 19 November 2026

Can Pi deliver more complete engineering work when it keeps a small, task-local input catalog and output checklist?

## Getting started

Use an Ubuntu VPS or Linux machine with Docker and uv. From an empty working directory, clone the evaluator beside the two Path checkouts. Authenticate to GitHub if your account needs it.

```bash
git clone --branch template/pi-opus --single-branch https://github.com/EndPx/Path.git starter
git clone --branch exp/01-context-engineering --single-branch https://github.com/EndPx/Path.git experiment
git clone https://github.com/google-research/ple.git ple
git -C ple checkout --detach 8320f0402fdca9f42476607f72bcfd5271cd50c9
uv tool install harbor==0.20.0 --with websockets
```

Set the same model and provider in both local copies of `submission.yaml`. The template defaults to Opus 5.5. For a direct Flash pilot with a billing-enabled AI Studio project, use `model_api: gemini/gemini-3.8-flash` and supply `GEMINI_API_KEY`. A `google-cloud/` declaration instead uses the PLE model proxy. Keep model credentials and `HF_TOKEN` in a private, owner-readable `path-pilot.env` file alongside `ple/`, `starter/`, and `experiment/`. You can use Hugging Face CLI login in place of `HF_TOKEN`. If the required credentials are already configured in the shell, omit `--env-file`. See the [model guide](https://github.com/google-research/ple/blob/8320f0402fdca9f42476607f72bcfd5271cd50c9/docs/models.md) for other providers. Use an endpoint whose data terms fit the dev set.

Start with `cooling-water-flush-plan`. It uses an automated grader. Its task container requests 4 CPUs and 8 GiB RAM, so account for the separate serve and egress containers when checking available VPS resources. Use the same dataset revision, reasoning settings, and resource limits in both runs.

```bash
cd ple
uv run python -m kit validate ../starter
uv run python -m kit validate ../experiment
run_tag=$(date -u +%Y%m%dT%H%M%SZ)
uv run python eval/run.py ../starter --env-file ../path-pilot.env \
  --tasks cooling-water-flush-plan --trials 1 --attempts 1 --no-export \
  --out "runs/exp01-starter-$run_tag"
uv run python eval/run.py ../experiment --env-file ../path-pilot.env \
  --tasks cooling-water-flush-plan --trials 1 --attempts 1 --no-export \
  --out "runs/exp01-experiment-$run_tag"
```

Validation checks configuration without calling a model. The scored commands may incur model charges. Use the same recorded model and dataset revision when comparing results. Open each run's `results.json` for score, runtime, and token usage, and its local trajectory and artifacts to see what changed. `--no-export` keeps the run outputs outside the entry. [Evaluator guide](https://github.com/google-research/ple/blob/8320f0402fdca9f42476607f72bcfd5271cd50c9/eval/README.md#run-the-dev-set)

Compare the final procedure with the requirements you annotated from allowed sources. In the trajectory, check whether Pi used the catalog, updated its checklist, and addressed steps that the starter omitted.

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

| Source | Finding or practice | Path design decision |
| --- | --- | --- |
| [Anthropic, Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) | A just-in-time agent keeps lightweight pointers and opens the underlying material when it needs the evidence. On-demand exploration also costs tool calls. | Build a shallow file catalog and let Pi open original sources as needed. Track file reads and context cost alongside completeness. |
| [Agentic Context Engineering, §3.1](https://arxiv.org/html/2510.04618v3#S3.SS1) | Itemized entries make local updates and selective retrieval possible. ACE evaluates this within a broader workflow that adapts a playbook across examples. | Keep editable notes scoped to one task. Pi updates the decision or requirement entry as new evidence appears. |
| [NASA Systems Engineering Handbook, Appendix D](https://www.nasa.gov/reference/system-engineering-handbook-appendix/) | A requirements verification matrix identifies each binding requirement, its source, and its verification approach. | Ask Pi to trace binding requirements from the source to the requested deliverable and keep the verification status separate from the write status. |

## Implementation and evidence

### EXP 1.1 — Reopen the original instruction at handoff

The harness exposes the verbatim instruction through the task-local read tool. The agent rereads it with the checklist before implementation and before completion. It updates only entries affected by new evidence. In the 1 million token MEP run, the agent searched the task filesystem for an instruction it had already received in the opening message.

ACE reports average gains of 10.6% on its agent evaluations using the full adaptive playbook. Lost in the Middle reports lower evidence retrieval when relevant information is positioned in the middle of long contexts. Reopening the original brief at the point of use is the Path adaptation. Compare EXP 1 and EXP 1.1 on instruction rereads and omitted binding requirements alongside token and runtime cost. [ACE](https://arxiv.org/html/2510.04618v3#S3.SS1) · [Lost in the Middle](https://aclanthology.org/2024.tacl-1.9/)

`context_engineering.py` creates a bounded path catalog and a notes file in the task's scratch directory. Pi can read the catalog and update its notes through the existing file tools. The checklist and source links are agent-maintained. Synthetic checks establish that these files are accessible during the run. The PLE hypothesis is that this workflow reduces omissions at a matched model and budget. That effect still needs a scored comparison.

### Per-requirement checkpoint

`path_checkpoint record_intake` assigns IDs such as `R1` and `R2`. Read the checklist with `action=read, doc=requirements`, optionally with one `requirement_id`. Use `update_requirement` with that ID to update its source, wording, status, output location or evidence. When the requirement, source or target changes, its status defaults to `pending` and old evidence is cleared. An explicit `verified` update needs the saved deliverable location and evidence of the check. Free-form notes can be edited separately.

The harness stores the checklist and intake source list in private scratch for the current task. After a reset, Pi reloads the same row IDs and checklist. A synthetic test checks that updating one row preserves the others and that resuming after an EoCC reset keeps both the checklist and the intake gate. [ACE, structured context updates](https://github.com/ace-agent/ace/blob/82709de050e1db6e6ef2f07bcb0393560b94992a/ace/core/curator.py)


### Verifikasi lokasi deliverable

Pada pilot EOR, agent melaporkan sebuah ZIP di folder kerja yang berbeda dari tujuan yang diminta. Harness menampilkan satu tujuan file yang jelas dari brief sejak awal dan mengecek file aktual sebelum selesai. Jika file belum ada, kosong, atau bukan file reguler, hasil cek dapat memicu satu perbaikan selama masih ada waktu. Checklist tetap mencatat persyaratan lain, termasuk isi paket. Desain ini menempatkan metode verifikasi di samping persyaratan dan sumbernya, mengikuti prinsip matriks verifikasi NASA.

Uji dengan fixture yang menaruh paket di folder yang salah, kemudian di tujuan yang benar. Pada pilot PLE, ukur kapan file tujuan pertama tersedia dan apakah evaluator berhasil mengumpulkannya. [NASA Systems Engineering Handbook, Appendix D](https://www.nasa.gov/reference/system-engineering-handbook-appendix/)

### Checkpoint dan pemulihan context

Pi menyimpan kandidat awal di tujuan brief dan memperbarui checkpoint di working notes dengan lokasi file, cek terakhir, persyaratan yang masih terbuka, dan langkah berikutnya. Setelah compaction, ringkasan membawa petunjuk untuk membuka ulang brief, checkpoint, dan file hasil. Catat cache hit pada panggilan utama sebelum compaction, pada panggilan ringkasan, dan pada panggilan utama pertama sesudahnya. Jika provider tidak melaporkan usage, catat sebagai tidak tersedia. [Anthropic Engineering](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)

Uji sintetis Pi + DeepSeek 1017 MaaS pada 6 Desember 2026 memakai compaction manual. Panggilan sebelum compaction mencatat 11.520 dari 11.690 input token cache hit. Ringkasan standar mencatat 0 dari 7.024. Panggilan pertama sesudah compaction mencatat 0 dari 5.306 dan panggilan berikutnya 5.120 dari 5.317. Trajectory baseline yang sudah tersimpan menyediakan total per task, sehingga angka sekitar compaction berasal dari fixture sintetis.

Dalam satu probe sintetis dengan data baru, instruksi ringkasan di akhir prompt memperoleh 11.520 cache hit dari 11.790 input token dan mempertahankan nama file fixture. Ringkasan standar dalam probe itu memperoleh 0 dari 7.054. Hasil ini mendukung pengukuran biaya panggilan ringkasan dan waktu pemulihan cache pada task panjang. Perbandingan skor, kualitas ringkasan teknik, dan biaya total masih memerlukan public task. Varian gabungan memakai compaction bawaan secara default. Pengujian EoCC terpisah diaktifkan dengan `PATH_EOCC_128K="1"` untuk rute OpenAI-compatible GLM 5.2. [DeepSeek Harness, cache prefix](https://github.com/deepseek-ai/deepseek-harness/blob/da0d9842537f4ce472691d53ad9467eaa5a0b0a8/.agents/notes/archived/bug-fix/2026-07-21-compaction-summary-prefix-cache-reuse.md)
