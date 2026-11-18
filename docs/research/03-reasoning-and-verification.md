# Tool augmented reasoning and independent verification

Experiment 3 combines two ideas while keeping their effects measurable:
use tools to produce a solution, then use sufficiently independent evidence or
checks to test it. Calling an interpreter and asking the model to approve its
own result are not equivalent kinds of verification.

## T01 PAL Program aided Language Models

[Gao et al., arXiv v2, 27 January 2023](https://arxiv.org/html/2211.10435v2).
Review scope: method, results, and the interpreter ablation.

**Evidence.** PAL generates executable programs from natural-language problems
and delegates computation to an interpreter. Its analysis compares actual
execution with asking the model to produce the result itself.

**Boundary.** Execution is correct only relative to the generated program and
inputs. An incorrect interpretation, unit, or formula can execute successfully.
Math and symbolic benchmarks do not establish engineering-code compliance.

**Path hypothesis.** Execute numerical calculations and retain named quantities,
units, formulas, and outputs. Verify critical inputs against sources rather than
assuming that a zero exit code proves the design.

## T02 Program of Thoughts Prompting

[Chen et al., Disentangling Computation from Reasoning for Numerical Reasoning Tasks, arXiv v4, 23 October 2023](https://arxiv.org/html/2211.12588v4).
Review scope: method, ablations, and value-grounding versus logic-error analysis.

**Evidence.** PoT separates language reasoning from executable computation and
evaluates math and financial QA. Its error analysis explicitly distinguishes
assigning the wrong values to variables from generating the wrong computation.

**Boundary.** Better arithmetic does not fix wrong evidence selection. The
reported gains do not predict a Flash or Qwen improvement on PLE.

**Path hypothesis.** Compare numerical solution generation with and without
explicit execution while inspecting both value grounding and calculation logic.
This source connects the PDF experiment to the reasoning experiment.

## T03 CRITIC

[Gou et al., Large Language Models Can Self Correct with Tool Interactive Critiquing, arXiv v4, 21 February 2024](https://arxiv.org/html/2305.11738v4).
Review scope: tool-interactive critique, mathematical synthesis, and tool/no-tool comparisons.

**Evidence.** CRITIC revises candidate answers using tool observations and
examines the contribution of external feedback. Some tables separately report
oracle settings that know which answers need correction.

**Boundary.** Search and external APIs used in some experiments are not permitted
PLE solving tools. Oracle-selected correction must not be treated as deployable
performance. More critique also spends extra calls and time.

**Path hypothesis.** Compare unsupported review with feedback from task-local
checks under the same total budget. Decide whether to revise using information
available to the harness, never official correctness labels.

## T04 Chain of Verification Reduces Hallucination in Large Language Models

[Dhuliawala et al., arXiv v2, 25 September 2023](https://arxiv.org/html/2309.11495v2).
Review scope: draft, verification-question, independent-answer, and revision stages.

**Evidence.** CoVe generates verification questions, answers them separately to
reduce bias from the draft, and then revises the response. Its evaluation focuses
on factual QA and long-form generation.

**Boundary.** A separate call to the same model does not establish statistical
independence or engineering correctness. Isolated answers can still share wrong
knowledge and assumptions.

**Path hypothesis.** Test focused source-backed questions such as which revision
governs or where a capacity limit is stated. Reopen the source instead of asking
the reviewer only to endorse the original narrative.

## T05 Large Language Models Cannot Self Correct Reasoning Yet

[Huang et al., arXiv v2, 14 March 2024](https://arxiv.org/html/2310.01798v2).
Review scope: intrinsic-versus-oracle setup, results, and discussion.

**Evidence.** On the tested reasoning tasks and models, intrinsic correction
without external feedback often fails to improve accuracy and can change correct
answers into wrong ones. Oracle stopping conditions produce a different setting.

**Boundary.** This is not proof that every current model or every form of
reflection fails. It specifically motivates measuring revision quality rather
than assuming it.

**Path hypothesis.** Count wrong-to-right repairs and right-to-wrong regressions.
Compare correction against keeping the first result and spending the same budget
on a fresh candidate.

## T06 Robust Planning with Compound LLM Architectures An LLM Modulo Approach

[Gundawar et al., arXiv v1, 20 November 2024](https://arxiv.org/html/2411.14484v1).
Review scope: critics, evaluation setup, feedback variants, and assumptions.

**Evidence.** The system proposes candidates and uses external critics for hard
and soft constraints, evaluated on planning and scheduling domains. The study
uses benchmark checking code as critics in its experiments.

**Boundary.** PLE does not permit giving its official graders to the solver.
Correctness guarantees require sound checks covering the relevant specification;
an incomplete, incorrectly grounded engineering checker cannot inherit them.

**Path hypothesis.** Build task-general checks from permitted instructions and
inputs. Report exactly which properties pass, fail, or remain unchecked, and use
failures as targeted repair feedback.

## T07 SWE agent Agent Computer Interfaces Enable Automated Software Engineering

[Yang et al., arXiv v3, 11 November 2024](https://arxiv.org/abs/2405.15793v3).
Review scope: abstract, interface contribution, benchmarks, and metadata.

**Evidence.** SWE-agent investigates interfaces tailored for language-model
agents, including repository navigation, file editing, and program execution.
Its evaluation links interface design to software-task performance.

**Boundary.** Software-test success is not equivalent to valid CAD geometry or
engineering calculations. The abstract's headline scores are not a causal
estimate for adding any one tool to Path.

**Path hypothesis.** Compare otherwise equivalent tools with clearer parameters,
bounded outputs, source identifiers, and actionable error messages. Measure
misuse and recovery calls as well as final score.

## Independence should be described precisely

These are experimental distinctions, not claims of formal independence:

| Check | Additional evidence | Remaining shared failure |
| --- | --- | --- |
| Ask the solver to review its own explanation | Often no new observation | Same assumptions and evidence |
| Ask a separate review call to consult original sources | New retrieval or reading | Same model's perceptual and domain errors |
| Recompute with a different formula or invariant | Alternative mathematical relation | Common bad input or wrong applicability |
| Reopen exported files and measure their contents | Actual delivered artifact | Incomplete or incorrect checking rules |

The strongest applicable check depends on the property. Count and sum checks,
dimensional analysis, inverse calculations, independent geometry measurements,
and cross-file reconciliation target different failures. No one check certifies
all engineering correctness.

## Supporting implementation documentation

- [Pint quantities and unit conversion](https://pint.readthedocs.io/en/stable/getting/tutorial.html)
  provides examples of tracking units and dimensionality. Dimensional consistency
  can reject some errors but cannot establish the physical model's applicability.
- [IfcOpenShell validation](https://docs.ifcopenshell.org/autoapi/ifcopenshell/validate/index.html)
  and [geometry processing](https://docs.ifcopenshell.org/ifcopenshell-python/geometry_processing.html)
  distinguish inspecting an IFC model's structure from processing its geometry.
  A schema-valid IFC file is not automatically a feasible site design.

These documentation links were checked on 17 November 2026. They identify
capabilities to investigate, not selected dependencies or measured resource fits.

## Candidate comparisons

1. Existing starter versus explicit executable calculations; the starter already
   has a shell, so this tests an enforced working practice rather than first-time
   availability of code execution.
2. Executable calculations alone versus calculations plus source-grounding checks.
3. Unsupported reflection versus evidence-backed review under matched budgets.
4. Evidence-backed review versus alternate candidate generation at equal cost.
5. Internal-data checks versus reopening the actual exported workbook, drawing,
   model, or archive.

Checkers are part of the system under test. Before trusting a pass, use small
hand-audited examples and deliberately incorrect candidates to see what the
checker catches and misses. Keep these diagnostics outside the solver's answers.
