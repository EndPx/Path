# EXP 2 — PDF and drawing reading

Implementation plan · 19 November 2026

Can the agent recover the correct value, unit and object from engineering documents at an acceptable cost?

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

Start with the same preselected pages or sheets for both readers. Use a small human-checked set covering a clear digital value, a merged header or footnote, a scan, a dense callout, objects on overlapping crops and a question with insufficient evidence. Review values **and their associations**, counting misses and duplicate objects separately.

Use the PDFs and workbooks in `pre-application-capacity-response` and the raster plans in `data-hall-device-takeoff` for public diagnostics. Compare the starter to selective text/table or overview/crop reading with matched model settings and budgets. Test promising changes on full tasks with ordinary source selection. Include `data-hall-mep-routing` to measure whether visual reading improves the delivered routing solution. Record the official score alongside reading accuracy and cost.

## Research basis

| Source | Finding or practice | Path design decision |
| --- | --- | --- |
| [OmniDocBench](https://arxiv.org/html/2412.07626v2) | Its evaluation separates text, tables, formulas, layout, and reading order. A correct string can still lose its place or meaning in the document. | Return PDF text with page provenance and retain a visual view for checking table associations and footnotes. |
| [DrawingVQA, error analysis](https://arxiv.org/html/2607.15418#A7) | Construction drawings require grounding a symbol or note in the correct object and location. Recognition and spatial association can fail independently. | Keep normalized crop coordinates tied to the displayed sheet. Evaluate the callout together with the object it describes and reconcile duplicate observations across crops. |
| [LED-BENCH, §4.4](https://arxiv.org/html/2610.19571#S4.SS4) | The paper reports 36.38% for whole-sheet answering and 49.34% with fixed overlapping crops on its reported comparison. Other rereading strategies vary by discipline. | Offer overview and selective detail crops, then measure object-level accuracy and rendering overhead on the same pages. The current tool accepts requested boxes. |

## Evidence to collect

Check that a known PNG reaches the model and can be interpreted through the exact API adapter under test. Keep the model, provider, input modalities, and task budget matched between the starter and EXP 2. Report transport failures separately from reading errors. Record the source location, object, value, and unit before assessing the final deliverable. The published crop scores describe LED-BENCH. Path's PLE score and cost deltas still need measurement.
