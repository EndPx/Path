# EXP 3 — Reasoning and verification

Implementation plan · 19 November 2026

Can feedback about an identifiable engineering error improve the candidate and the file eventually delivered?

## Getting started

Use an Ubuntu VPS or Linux machine with Docker and uv. From an empty working directory, clone the evaluator beside the two Path checkouts. Authenticate to GitHub if your account needs it.

```bash
git clone --branch template/pi-opus --single-branch https://github.com/EndPx/Path.git starter
git clone --branch exp/03-reasoning-verification --single-branch https://github.com/EndPx/Path.git experiment
git clone https://github.com/google-research/ple.git ple
git -C ple checkout --detach 8320f0402fdca9f42476607f72bcfd5271cd50c9
uv tool install harbor==0.20.0 --with websockets
```

Set the same model and provider in both local copies of `submission.yaml`. The template defaults to Opus 5.5. For a direct Flash pilot with a billing-enabled AI Studio project, use `model_api: gemini/gemini-3.8-flash` and supply `GEMINI_API_KEY`. A `google-cloud/` declaration instead uses the PLE model proxy. Keep model credentials and `HF_TOKEN` in a private, owner-readable `path-pilot.env` file alongside `ple/`, `starter/`, and `experiment/`. You can use Hugging Face CLI login in place of `HF_TOKEN`. If the required credentials are already configured in the shell, omit `--env-file`. See the [model guide](https://github.com/google-research/ple/blob/8320f0402fdca9f42476607f72bcfd5271cd50c9/docs/models.md) for other providers. Use an endpoint whose data terms fit the dev set.

Start with `mv-conveyance-study`. It uses an automated grader. Its task container requests 4 CPUs and 8 GiB RAM, so account for the separate serve and egress containers when checking available VPS resources. Use the same dataset revision, reasoning settings, and resource limits in both runs.

```bash
cd ple
uv run python -m kit validate ../starter
uv run python -m kit validate ../experiment
run_tag=$(date -u +%Y%m%dT%H%M%SZ)
uv run python eval/run.py ../starter --env-file ../path-pilot.env \
  --tasks mv-conveyance-study --trials 1 --attempts 1 --no-export \
  --out "runs/exp03-starter-$run_tag"
uv run python eval/run.py ../experiment --env-file ../path-pilot.env \
  --tasks mv-conveyance-study --trials 1 --attempts 1 --no-export \
  --out "runs/exp03-experiment-$run_tag"
```

Validation checks configuration without calling a model. The scored commands may incur model charges. Use the same recorded model and dataset revision when comparing results. Open each run's `results.json` for score, runtime, and token usage, and its local trajectory and artifacts to see what changed. `--no-export` keeps the run outputs outside the entry. [Evaluator guide](https://github.com/google-research/ple/blob/8320f0402fdca9f42476607f72bcfd5271cd50c9/eval/README.md#run-the-dev-set)

Pick a total and tolerance supported by the task sources. Check whether Pi calls `verify_table` on the candidate and the final workbook or archive member, and whether any repair appears in the exported file.

## First implementation

1. Use the starter's existing shell for an executable calculation or schedule. Keep the input quantities, units, assumptions and candidate in task-local working space.
2. Check a property derived from the permitted task instruction or original input. The first diagnostic targets a finish-to-start relationship. Read the relevant predecessor independently of the candidate generator's intermediate list. Compare the candidate start and finish times on the same time basis.
3. Report the failing rule, source, output location and observed values. For example, B starts at 13:00 while its required predecessor A finishes at 14:00. Give the agent one proposed repair opportunity in the first comparison, then check affected activities again. Keep the initial candidate for public-run analysis.
4. Reopen the final file at the required submission path. For an archive, read the actual CSV inside it and apply the same check. Record which properties passed, failed or still need assessment. A precedence check only covers the tested scheduling rule.

Implement reusable checks for properties present in permitted inputs. The public grader and committed reference outputs are for evaluator-side analysis. The solver never consumes either.

## Diagnostic and full-task comparison

### Implemented capability

The branch implements `verify_table` for CSV and XLSX files, including exact members inside a ZIP. It reopens the requested file through the relay and checks either numeric finish-to-start dependencies from a separate source table or a decimal sum against a source-derived total and tolerance. It reports source, output location and actual versus required values. Workbook values are read from saved cells. Missing formula caches are reported as unchecked when a required value cannot be parsed. Pi uses the existing shell for calculation and the verifier for candidate and final-file checks. Geometry and other engineering verification still require task-derived checks.

Two optional rules audit a selected design against independently sourced inputs. Use `peak_power` on one saved scenario row when the source basis supports load divided by effective COP, fan shaft power adjusted for operating fraction and drive efficiency, and hydraulic power adjusted for pump/drive efficiency. Supply flow in m³/s, differential pressure in Pa and the coincidence limit in kW. Check the reported chiller, fan, pump and total kW, then compare the recomputed total with the source limit. Rounding tolerance applies only to reported values.

Use `present_value` on an exact XLSX cell, including a workbook inside the ZIP. Supply the cumulative study and construction-delay factors from the same source series and base date. The check compares their difference with the saved factor. Both rules report source locations and calculated values. They require the agent to establish the applicable inputs from project sources. One peak check covers the selected scenario.

When the project supplies a worked verification case, run `verify_solver_example` before the full analysis. The runner imports the same solver used for the design and prints one JSON object with computed `{value, unit}` pairs. Provide the expected metrics, absolute tolerances, and exact source location separately. Use the source's unit and load basis for both sides. The harness runs the Python runner through the task relay and compares the results in the serve container. A mismatch names the metric and reports the actual and expected values. Missing results, malformed output, and timeouts remain unchecked.

Repair the candidate solver after a failed comparison and rerun the same worked example. This check covers the supplied example. The solver workflow instructs Pi to invoke it before the broader run. Test it with a two-spring fixture in which a stiffness scale error preserves force balance while changing the displacement.

### Comparison plan

Use three small fixtures: a valid schedule, a predecessor violation and a corrected schedule with a stale CSV in its final ZIP. Verify that the check accepts the first, localizes the second and detects the discrepancy in the third.

Compare the starter with a source-backed check on `mv-conveyance-study`, `roof-deck-design` and `data-hall-mep-routing`. Use the scheduling fixtures to test the verification workflow and select an applicable property for each public task from its instructions and baseline output. Examples include workbook totals or units, consistency across deliverables, and routing geometry. If the baseline already executes the arithmetic, start by measuring the extra value of checking. Track repairs, new regressions, final-artifact correctness, tokens and runtime.

## Research basis

The agent guidance follows a generate, test, critique and recheck loop over the saved artifact. Report the governing source, expected result, observed result and candidate location. Repair the candidate once when time permits and repeat the same check on the revised file. A passing local check covers its declared rule. [CRITIC implementation](https://github.com/microsoft/ProphetNet/blob/5cf70eb41cdaa1d8faa3e1265d95ee5792d49a53/CRITIC/src/program/critic.py#L59) · [LLM-Modulo](https://arxiv.org/abs/2411.14484)

**EXP 3.1 — Artifact feedback and repair.** The agent writes and runs a candidate early. For IFC, it passes the actual emitted file and task-derived class/type requirements to `verify_ifc`. The tool reports EXPRESS errors and counts of objects with measurable geometry when the task environment has IfcOpenShell. The agent uses a failed check to make a focused repair, then reruns the same check. The workflow instruction asks for one repair attempt. The checks cover schema and class geometry. Connectivity and coverage remain separate task-specific measurements.

For a site IFC with an explicitly declared output and DCD_Networks, the completion check reads that final file through the task relay. The checker uses the serve bundle to project building Body geometry into world XY, form each road corridor from its width and centerline, and report positive-area overlaps. Road ends use flat caps. Boundary contact alone is not an overlap. A checker failure includes the road and building IDs so Pi can repair the existing file and run the same check again.

Run the synthetic fixture tests with `python -m unittest discover -s tests -v` after installing the branch dependencies. The fixtures cover both polyline encodings, width-only overlap, boundary contact, metre normalization, and checking the declared file instead of a scratch copy.

For an explicitly declared ZIP, the harness adds the brief's early checkpoint to Pi's instructions. When a step target is present, it samples the actual archive halfway to the target and again at the target, counting completed Pi turns. A missed checkpoint is logged while the agent continues. Before completion, the harness reopens the declared archive, checks integrity and explicitly named members, and uses the same bounded repair pass when those checks fail. A report specified at the ZIP root needs a nonempty report-format file there. Named members can appear in an inline contents clause or in a bulleted or numbered list under it, including a wrapped introduction. Table contents and engineering requirements need separate checks.

When the brief identifies one Python deliverable and specifies IFC4 output through the first positional argument, the harness runs the submitted script in the task environment from the project directory. It passes a fresh temporary output path and checks the resulting IFC4, including schema and measurable geometry for the required classes. EXPRESS rules are checked when the task environment includes their pytest dependency. A missing or unchanged script, a generator error, or a failed IFC check can trigger the bounded repair pass. Synthetic fixtures cover the output argument, invalid IFC, and segments without geometry.

For IFC authoring briefs, the harness also inventories task IFCs before the first pass and checks up to three changed IFCs before completion. It derives explicitly named segment classes from the brief and checks for geometric flow segments when the brief asks for routing without specifying classes. A missing or failing IFC triggers at most one additional Pi pass with the original brief and the findings, subject to the remaining deadline. If the task lacks the checker or the check times out, the harness reports the check as unavailable. The automatic check cannot establish class coverage for every service from a generic routing brief.

The CRITIC ablation reports higher results with tool feedback than without it on the reported LLaMA-2 question-answering comparisons. LLM-Modulo uses external checks to give targeted feedback. Path measures the change through check invocation, detected failures, repairs and official score on matched trials. [CRITIC, Appendix D](https://arxiv.org/html/2305.11738#A4) · [LLM-Modulo](https://arxiv.org/html/2411.14484v1)

| Source | Finding or practice | Path design decision |
| --- | --- | --- |
| [PAL](https://arxiv.org/html/2211.10435v2) and [Program of Thoughts](https://arxiv.org/html/2211.12588v4) | Both delegate numerical computation to an interpreter. The PoT error analysis also separates incorrect input values from incorrect calculation logic. | Run calculations through the existing shell. Recheck sources and units independently before relying on computed values. |
| [LLM-Modulo planning](https://arxiv.org/html/2411.14484v1) | An external verifier checks the proposed plan and gives feedback for targeted revision. | Return the failed rule, source, output location, and actual versus required values using a check derived from allowed task inputs. |
| [PLE, §5.3](https://arxiv.org/html/2610.30537#S5.SS3) | The authors report that Opus 5.5 with Claude Code satisfied 91% of constraints on average on co-authored items, while 41.3% of items cleared every hard constraint. | Reopen the final deliverable and record which properties passed, failed, or could not be checked. Measure coverage and correctness as separate outcomes. |

## Evidence to collect

The current implementation checks table totals and finish-to-start precedence when Pi invokes `verify_table`. Test it first on a table or schedule with an independent expected value. Track whether each failing check leads to a repair that survives export, and whether the repair changes other rows. If traces show Pi skipping the final check, compare the current version with a pre-completion check as a separate ablation. For the site IFC checker, record detected road overlaps, repair outcomes, and the official score when scored evaluation starts.


### Verifikasi kapasitas saat aktivitas bertumpuk

Pilot Frame sudah lulus precedence dan kelengkapan ZIP pada baseline. Verifier masih menemukan masalah kapasitas dan kelayakan. Rule concurrent_capacity menghitung total pemakaian saat interval saling bertumpuk, per resource. Agent memasok tabel interval dari CSV atau XLSX kandidat, termasuk anggota ZIP, dan tabel kapasitas dari sumber proyek terpisah. Batas sumber dan penggunaan menggunakan satuan yang sama. Interval dapat berurutan pada titik akhir yang sama tanpa dihitung bertumpuk.

Temuan memuat resource, rentang waktu, penggunaan aktual, batas, dan baris sumber. Jalankan check yang sama setelah repair pada file aktual. Tujuannya menguji satu constraint yang bisa diverifikasi secara independen, dengan pola generate–test–critique dari LLM-Modulo. Cakupan check terbatas pada kapasitas yang dinyatakan dalam rule. [LLM-Modulo](https://arxiv.org/html/2411.14484v1) · [PLE, analisis kegagalan](https://arxiv.org/html/2610.30537#S5.SS3)

### Verifikasi file terakhir sebelum selesai

Harness menyisakan waktu untuk membuka dan memeriksa kandidat aktual yang sudah tersimpan, termasuk saat Pi berhenti pada batas waktunya sendiri. Untuk kontrak ZIP, Python generator, dan IFC yang dikenali, harness menjalankan verifier yang sesuai. Jika cek menemukan masalah dan waktu cukup untuk memperbaiki serta mengecek ulang, jalankan satu repair pass lalu pakai verifier yang sama pada file terbaru. Jika hasil cek masih gagal, laporkan temuannya bersama hasil terbaik yang sudah tersimpan. [Claude Code, agentic loop](https://code.claude.com/docs/en/how-claude-code-works#the-agentic-loop) · [Anthropic Engineering](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)

### Jadwal dengan resource terbatas

Branch gabungan menyediakan solve_schedule melalui helper Python lokal. Agent meminta schema, menyimpan JSON input di workspace task, lalu meminta jadwal dengan slot waktu, opsi aktivitas, predecessor, kebutuhan serentak, kuota per periode, dan biaya opsi dalam satuan konsisten. Mode harus punya dasar proyek. CP-SAT mengembalikan jadwal minimum-cost untuk model yang disuplai, atau kandidat feasible apabila batas waktu tercapai. Biaya per mode dan laju pemakaian per slot berasal dari input. Semua aktivitas berbagi kapasitas dalam satu jadwal. Untuk resource yang tertahan di antara aktivitas, gunakan reservations dengan titik awal dan akhir yang merujuk ke event aktivitas, serta offset jika dibutuhkan. Jika proyek memakai skema biaya atau perpindahan stok yang bergantung pada keputusan lain, agent harus memodelkan hubungan itu secara eksplisit atau memeriksa dan menjelaskan hasilnya sebelum menggunakan jadwal.

EXP 3.1 memeriksa precedence, kapasitas serentak, dan batas kumulatif pada tabel berlabel periode. Periksa file ekspor dan batas dari sumber proyek. Catat pemanggilan solver, jadwal yang benar-benar dipakai, hasil verifikasi, dan skor dengan evaluator. [Sayah, Multi-Mode Project Scheduling](https://doi.org/10.1016/j.cor.2023.106147)
