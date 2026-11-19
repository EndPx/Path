# Initial research for Path experiments 1–3

Reviewed on 17 November 2026. These notes support brainstorming and experiment
selection. They do not select an architecture, install dependencies, or change
the harness. No Path baseline or experiment has been measured.

See the [four current experiment plans](../experiments/README.md) for the
implementation sequence, EXP 4 reading, and evaluation design. This initial
research pack covers the following topics:

1. Context engineering: map input documents, relationships, requirements, and
   expected output artifacts, inspired by Obsidian and Graphify.
2. PDF reading: improve locating and extracting text, tables, and visual evidence.
3. Tool-augmented reasoning and independent verification: execute calculations
   and check candidate deliverables using evidence beyond unsupported reflection.

## Reading map

| Document | What it provides |
| --- | --- |
| [Context and input/output mapping](01-context-and-input-output.md) | Eight annotated sources on indexes, graphs, provenance, and requirements traceability |
| [PDF and drawing understanding](02-pdf-and-drawing-understanding.md) | Seven annotated research sources and practical documentation |
| [Reasoning and verification](03-reasoning-and-verification.md) | Seven annotated sources on executable reasoning, critique, and verifier limitations |
| [Experimental questions](04-experimental-questions.md) | Candidate comparisons, measurements, and transfer checks for the three experiments |

Together with the three shared references below, the pack contains 25 core
sources. Library documentation is supporting material, not evidence of PLE gains.

## Read these first

| Order | Reading | Question to bring to the discussion |
| --- | --- | --- |
| 1 | R01, PLE, sections 3.1, 3.2, 5.1, and the failure analysis in 5.3 | What is actually scored, and which failures prevent usable output? |
| 2 | C01, Effective context engineering | What should be loaded now, and what should remain a retrievable reference? |
| 3 | C02, Document Summary Index, then C07, NASA requirements matrix | Can a document catalog plus output checklist solve much of our problem? |
| 4 | P02, DocBench, section 3.2 | Is a failure in locating evidence, extracting it, or calculating from it? |
| 5 | P01, OmniDocBench, sections 4 and 5 | How should text, table, formula, and reading-order accuracy be separated? |
| 6 | P04, DrawingVQA | Which drawing questions require more than reading characters? |
| 7 | T01, PAL, and T02, Program of Thoughts | Which calculations should be executed rather than completed in prose? |
| 8 | T03, CRITIC, together with T05, Cannot Self-Correct | What new evidence does a review step actually provide? |
| 9 | T06, LLM-Modulo | Which properties can our own checks verify, and what remains unchecked? |

The remaining readings investigate richer graphs, visual retrieval, context
updates, tool interfaces, and ways to test these proposals.

## How to interpret the evidence

- **Empirical research:** evidence for the stated datasets, models, tools, and
  conditions. Transfer to Path is a hypothesis.
- **Engineering article:** first-party implementation experience; useful guidance,
  but not a controlled PLE comparison.
- **Standard or handbook:** definitions and traceability practices, not an AI
  benchmark result.
- **Project documentation:** features and claims of that project; not independent
  evidence for expected score or cost improvements.

Each source card states its review scope. Some were screened through the
abstract and metadata; others include selected methods, results, and limitations.
This is an annotated research pack, not a claim that every paper and supplement
has been read in full or reproduced. Dates identify the reviewed publication or
revision where available. Mutable product pages were checked on the review date.

## Shared references

### R01 PLE Physical Engineering's Last Exam

[Paper, arXiv v2, 30 October 2026](https://arxiv.org/html/2610.30537v2).
Review scope: grading sections and failure analysis.

**Evidence.** PLE evaluates engineering deliverables with weighted rubrics,
executable checks, and some hybrid checks. Many co-authored tasks combine
constraint satisfaction with an objective and a hard-constraint gate; site and
MEP tasks retain special scoring. The paper reports both absent deliverables
and submitted files receiving zero among failures.

**Boundary.** The paper's aggregate results cover 85 tasks. The competition's
56-task hidden evaluation and current rules must be distinguished from those
aggregate results.

**Path hypothesis.** Source fidelity, feasibility checks, and complete artifacts
could matter more than making a response sound more polished. Diagnose the first
material error before selecting a modification.

### R02 Demystifying evals for AI agents

[Anthropic engineering article, 9 January 2026](https://www.anthropic.com/research/demystifying-evals-for-ai-agents).
Review scope: evaluation structure, graders, repeated trials, and outcomes.

**Evidence.** The article distinguishes tasks, trials, graders, transcripts, and
the final environment outcome. It discusses code-based, model-based, and human
evaluation and the need to inspect trajectories alongside aggregate results.

**Boundary.** This is engineering guidance, not evidence that a particular harness
change improves PLE.

**Path hypothesis.** Record extraction errors and resulting artifacts separately.
Use repeated runs on unstable cases and calibrated human checks where automated
measurement is incomplete.

### R03 Writing effective tools for agents with agents

[Anthropic engineering article, 11 September 2025](https://www.anthropic.com/research/writing-tools-for-agents).
Review scope: evaluation and tool-design principles.

**Evidence.** The article discusses tool boundaries, descriptions, meaningful
responses, and token-efficient results, with evaluations of how agents use tools.

**Boundary.** A useful interface for one agent may not transfer unchanged to Pi
or a different model. More tools are not inherently better.

**Path hypothesis.** Evaluate whether returned file, page, sheet, range, unit,
and truncation information reduces tool misuse and evidence loss.

## Decision boundaries for Path

The graph inspiration is conceptual. Installing Obsidian, Graphify, GraphRAG,
or a vector database is not an agreed requirement. A folder tree, an index, a
semantic graph, and a retrieval algorithm answer different questions.

Research examples that use web search, hosted parsers, extra models, or benchmark
critics are not automatically permitted during PLE evaluation. Follow the
[official model documentation](https://github.com/google-research/ple/blob/main/docs/models.md)
and [fair-play rules](https://github.com/google-research/ple/blob/main/docs/rules.md).
The solving harness must not read official graders, reference outputs, or saved
answer artifacts. Human development analysis must remain separate from solving.

Measure any implementation under the stated evaluation resource limits. CPU
support does not establish that a parser fits 4 GB RAM, and an externally hosted
vision or OCR service is not equivalent to a permitted local utility.
