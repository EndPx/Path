# PDF and engineering drawing understanding

Experiment 2 concerns locating evidence, recovering content and structure, and
presenting visual details to the agent. These capabilities should be measured
separately from the engineering calculation that uses the evidence.

## P01 OmniDocBench

[Ouyang et al., Benchmarking Diverse PDF Document Parsing with Comprehensive Annotations, arXiv v2, 25 March 2025](https://arxiv.org/html/2412.07626v2).
Review scope: evaluation metrics and sections 5.1-5.2.

**Evidence.** The benchmark evaluates text, tables, formulas, and reading order.
Comparisons show different strengths by document and layout type, including
problems with dense and complex pages.

**Boundary.** This version's models and parser rankings are historical. Parsing
scores do not measure whether an agent applies an engineering standard correctly.

**Path hypothesis.** Measure numeric cells, units, formulas, and reading order
separately. Compare native extraction, structured extraction, and targeted visual
reading on the same pages instead of choosing a parser from an overall ranking.

## P02 DocBench

[Zou et al., A Benchmark for Evaluating LLM based Document Reading Systems, 15 July 2024](https://arxiv.org/html/2407.10701).
Review scope: question categories and section 3.2's case and failure analysis.

**Evidence.** DocBench includes text, multimodal, metadata, and unanswerable
questions. Its case analysis separates locating a figure or table, extracting
values, and calculating an answer; failure can occur at any of those steps.

**Boundary.** Document QA differs from creating an engineering package. The
tested systems are not current Path configurations.

**Path hypothesis.** Label the first wrong step in each failure. Include questions
whose answer is absent so the agent is tested on evidence fidelity as well as
answer accuracy.

## P03 Dr DocBench

[Yang et al., A Comprehensive Benchmark for Expert Level and Difficult Document Parsing, arXiv v1, 31 May 2026](https://arxiv.org/html/2606.01393).
Review scope: difficulty-aware sampling, annotation scope, and reported findings.

**Evidence.** The benchmark deliberately selects difficult documents using
parser disagreement and includes expert-domain structures and cross-page layout.
Strong results on more familiar benchmarks do not reliably transfer to these cases.

**Boundary.** The hard-case sample is useful diagnostically but is not an estimate
of how often every failure occurs in PLE. Book-domain coverage is not equivalent
to engineering drawing coverage.

**Path hypothesis.** Include difficult PLE-relevant pages such as merged tables,
rotated annotations, formulas, and footnotes, alongside ordinary pages. Keep the
diagnostic hard-page score separate from full-task results.

## P04 DrawingVQA

[A Real World Benchmark for Multi Depth Visual Textual Reasoning on Construction Drawings, first-party project page, CVPR Findings 2026](https://joonv2.github.io/DrawingVQA/).
Review scope: first-party project description, task categories, and failure summary.
The linked conference PDF returned HTTP 403 during retrieval; this is not a
full-paper review.

**Evidence.** The project distinguishes visual reading, contextual interpretation,
and domain reasoning on dense construction drawings containing callouts,
schedules, and cross-references.

**Boundary.** Its "IFC drawings" means Issued for Construction, not BIM `.ifc`.
The small benchmark cannot establish a universal model ranking for PLE.

**Path hypothesis.** Compare reading an entire sheet with retaining that overview
plus targeted detail crops. Check label-to-object associations and cross-sheet
references, rather than treating OCR accuracy as complete drawing understanding.

## P05 ColPali

[Faysse et al., Efficient Document Retrieval with Vision Language Models, arXiv v6, 28 February 2025](https://arxiv.org/html/2407.01449v6).
Review scope: retrieval formulation, ViDoRe results, and latency/memory discussion.

**Evidence.** ColPali indexes page images with multi-vector representations,
preserving visual cues that text-only indexing can lose. Evaluation concerns
retrieving relevant pages, including visually rich documents.

**Boundary.** Correct retrieval does not establish correct extraction or design.
The model and index impose resource costs; the paper does not demonstrate a full
Path implementation within 2 CPUs and 4 GB RAM.

**Path hypothesis.** Treat page selection as a separate bottleneck. First compare
inexpensive catalog/text search with page-oriented retrieval on realistic corpus
sizes before considering a local visual embedding model.

## P06 VisRAG

[Yu et al., Vision based Retrieval augmented Generation on Multi modality Documents, arXiv v2, 2 March 2025](https://arxiv.org/abs/2410.10594v2).
Review scope: abstract, pipeline description, and publication metadata.

**Evidence.** VisRAG retrieves document-page images and uses a VLM for generation,
reducing dependence on a text-only parsing intermediate. It reports end-to-end
retrieval-and-generation gains on its tested document tasks.

**Boundary.** The reported gains are not PLE results. Visual-only processing can
still miss small labels or precise values, and its local models need resources.

**Path hypothesis.** Keep a visual route available for evidence that text loses,
then compare text-only, image-only, and selective combined reading. This is a
method comparison, not a commitment to deploy VisRAG itself.

## P07 Docling Technical Report

[Auer et al., arXiv v5, 9 December 2024](https://arxiv.org/html/2408.09869v5).
Review scope: processing pipeline and performance table.

**Evidence.** Docling combines native text and coordinates, page rendering,
layout detection, table reconstruction, and optional OCR. The early report's
225-page, OCR-disabled benchmark measured roughly 2.4-6.2 GB peak RSS across
backend choices, with 4- and 16-thread configurations.

**Boundary.** Those measurements are version- and workload-specific, not current
PLE sizing. CPU support alone does not establish a safe fit in a 4 GB container.

**Path hypothesis.** Benchmark a pinned configuration with limited concurrency,
page ranges, and preloaded model assets. Compare accuracy, cold start, peak RAM,
temporary storage, and total latency before selecting a backend.

## Supporting implementation documentation

- [pypdf text extraction](https://pypdf.readthedocs.io/en/stable/user/extract-text.html)
  explains missing structure, table positioning, and the distinction between
  extraction and OCR. Native text is not automatically reliable reading order.
- [PyMuPDF rendering and clipping](https://pymupdf.readthedocs.io/en/latest/recipes-images.html)
  documents producing page images and clipped regions. Library/model license and
  package size still need checking for any implementation choice.
- [Docling advanced options](https://docling-project.github.io/docling/usage/advanced_options/)
  documents model prefetching, offline usage, document limits, and pipeline
  controls. Runtime network restrictions make prefetching relevant.

These mutable docs were checked on 17 November 2026. None of the libraries has
been installed or benchmarked for these proposals.

## A diagnostic page set before expensive full task runs

Use a small set of permitted input pages covering ordinary digital text, scans,
tables with footnotes, small labels, formulas, and engineering drawings. Human
annotations should record the exact source region, expected value and unit,
row/column association, and whether the evidence is actually available.

Measure correct evidence location separately from correct extraction and correct
calculation. Preserve original page and crop coordinates, including rotation and
scale information, so outputs remain traceable. A crop must not silently discard
the legend, header, or note that changes a value's interpretation.

Do not equate exact transcription with complete semantic understanding. For
critical values, check numerical accuracy, sign, unit, and association with the
right element. A fluent page summary is not an adequate correctness metric.
