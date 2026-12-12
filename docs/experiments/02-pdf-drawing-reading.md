# EXP 2 — PDF and drawing reading

Implementation plan · 19 November 2026

Can the agent recover the correct value, unit and object from engineering documents at an acceptable cost?

## Getting started

Use an Ubuntu VPS or Linux machine with Docker and uv. From an empty working directory, clone the evaluator beside the two Path checkouts. Authenticate to GitHub if your account needs it.

```bash
git clone --branch template/pi-opus --single-branch https://github.com/EndPx/Path.git starter
git clone --branch exp/02-pdf-drawing-reading --single-branch https://github.com/EndPx/Path.git experiment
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
  --out "runs/exp02-starter-$run_tag"
uv run python eval/run.py ../experiment --env-file ../path-pilot.env \
  --tasks data-hall-device-takeoff --trials 1 --attempts 1 --no-export \
  --out "runs/exp02-experiment-$run_tag"
```

Validation checks configuration without calling a model. The scored commands may incur model charges. Use the same recorded model and dataset revision when comparing results. Open each run's `results.json` for score, runtime, and token usage, and its local trajectory and artifacts to see what changed. `--no-export` keeps the run outputs outside the entry. [Evaluator guide](https://github.com/google-research/ple/blob/8320f0402fdca9f42476607f72bcfd5271cd50c9/eval/README.md#run-the-dev-set)

For a known drawing callout, confirm that both runs actually deliver the PNG to the model before scoring visual differences. Check whether `read_document_view` resolves the callout to the correct object and whether the resulting count appears correctly in the exported takeoff.

## First implementation

- Confirm that the intended model and adapter receive image inputs with a small labeled image. Pi already recognizes PNG and JPEG. Its fallback for an unrecognized model declares text-only inputs.
- For digital prose, extract the relevant text with its page location. For tables, retain the item, row, column header, unit and governing footnote. Render a region containing the header and row when the extraction loses their association. Use OCR selectively on scanned material.
- For drawings, keep a whole-sheet overview and read detail crops with coordinates in the original sheet. Preserve rotation and scale. When counting devices across overlapping regions, reconcile their sheet positions before summing.
- Return the observation, source location and any ambiguity to the agent. A symbol with an unreadable label or an unresolved leader line stays uncertain. A later cross-file search can use the observation.

The harness and task files live in separate containers. Use the relay for permitted file access and choose the parser's execution location explicitly. Prototype one page at a time. Check image transport, peak memory, temporary disk, preprocessing time and cold start under the evaluator limits before selecting a heavy dependency.

## Diagnostic and full-task comparison

### Implemented capability

The branch implements `read_document_view`. It returns native PDF layout text with its page number, or a PNG overview or normalized crop with source coordinates. Pinned pypdf, PDFium and Pillow run in the serve container using bytes obtained through the existing file relay. Image-only pages are identified by the absence of native text, so Pi can switch to a visual view. Crop output is limited to 1,600 pixels on its longest edge. The starter's file transfer limit also applies. OCR engine selection and measured PLE performance remain future evaluations.

### Comparison plan

**EXP 2.2 — Search then reread.** For an unresolved fact, use the overview to find multiple plausible regions. Call `read_document_view` with `mode: search_reread`, two to six distinct candidate boxes with evidence notes, and one or two one-based selected indices. The tool returns only the selected crops with their normalized source coordinates. The agent chooses the regions and reconciles their observations against the overview.

LED-BENCH reports 49.74% domain-average accuracy for search then reread, 49.34% for fixed overlapping crops, and 36.38% for whole-sheet answering. Fixed crops had the strongest point estimate in Mechanical and Transportation. The paper normally used three model calls for search then reread and one for fixed crops. Path implements the sequence through agent instructions and the existing tool. Compare the starter and EXP 2.2 on correct source region, extracted facts, cost and deliverable score. [LED-BENCH, Table 5 and Appendix G](https://arxiv.org/html/2610.19571#A7)

Start with the same preselected pages or sheets for both readers. Use a small human-checked set covering a clear digital value, a merged header or footnote, a scan, a dense callout, objects on overlapping crops and a question with insufficient evidence. Review values **and their associations**, counting misses and duplicate objects separately.

Use the PDFs and workbooks in `pre-application-capacity-response` and the raster plans in `data-hall-device-takeoff` for public diagnostics. Compare the starter to selective text/table or overview/crop reading with matched model settings and budgets. Test promising changes on full tasks with ordinary source selection. Include `data-hall-mep-routing` to measure whether visual reading improves the delivered routing solution. Record the official score alongside reading accuracy and cost.

## Research basis

The agent guidance follows LED-BENCH's sequence: search the overview for plausible regions, reread up to two selected regions, and integrate the observations with the whole sheet. Record the object, source region and applicable revision before using a finding. LED-BENCH reports drawing-question accuracy. PLE deliverable quality requires a separate evaluation. [LED-BENCH, Appendix G](https://arxiv.org/html/2610.19571#A7)

| Source | Finding or practice | Path design decision |
| --- | --- | --- |
| [OmniDocBench](https://arxiv.org/html/2412.07626v2) | Its evaluation separates text, tables, formulas, layout, and reading order. A correct string can still lose its place or meaning in the document. | Return PDF text with page provenance and retain a visual view for checking table associations and footnotes. |
| [DrawingVQA, error analysis](https://arxiv.org/html/2607.15418#A7) | Construction drawings require grounding a symbol or note in the correct object and location. Recognition and spatial association can fail independently. | Keep normalized crop coordinates tied to the displayed sheet. Evaluate the callout together with the object it describes and reconcile duplicate observations across crops. |
| [LED-BENCH, §4.4](https://arxiv.org/html/2610.19571#S4.SS4) | The paper reports 36.38% for whole-sheet answering and 49.34% with fixed overlapping crops on its reported comparison. Other rereading strategies vary by discipline. | Offer overview and selective detail crops, then measure object-level accuracy and rendering overhead on the same pages. The current tool accepts requested boxes. |

## Evidence to collect

Check that a known PNG reaches the model and can be interpreted through the exact API adapter under test. Keep the model, provider, input modalities, and task budget matched between the starter and EXP 2.2. Report transport failures separately from reading errors. Record the source location, object, value, and unit before assessing the final deliverable. The published crop scores describe LED-BENCH. Path's PLE score and cost deltas still need measurement.


### Akses gambar dan batas ukuran request

Jalankan EXP 2.2 langsung terhadap baseline dengan model dan budget yang sama. Pada pilot takeoff, 56 pembacaan PNG melalui tool umum memperbesar history hingga relay lokal menolak request sebelum ZIP terkumpul. Pembacaan PNG, JPEG, dan WebP sekarang diarahkan ke Document Reader, sedangkan pembacaan teks dan GIF tetap tersedia pada tool umum. Model DeepSeek 1017 MaaS yang dipakai pilot mendeklarasikan input gambar melalui konfigurasi khusus model.

Satu tampilan atau crop dibatasi 256 KiB. PNG dipertahankan jika muat dan JPEG digunakan jika diperlukan, dengan koordinat serta ukuran gambar tetap tercatat. Overview yang masih terlalu besar diturunkan resolusinya agar seluruh sheet tetap terlihat. Untuk detail, minta crop yang lebih kecil. Search then Reread masih memilih paling banyak dua crop per panggilan. Cek gambar sintetis memastikan format dan koordinat crop yang dikirim oleh tool. Pada public task, catat jumlah overview dan crop, keberhasilan menemukan simbol, kapan paket pertama dibuat, dan skor verifier. Literatur menyokong pembacaan ulang wilayah terpilih. Perbaikan ukuran request dan titik handoff output berasal dari temuan pilot Path. [LED-BENCH, Table 5 dan Appendix G](https://arxiv.org/html/2610.19571#A7) · [Dokumentasi DeepSeek 1017](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/deepseek/deepseek-v41-flash-1017)
