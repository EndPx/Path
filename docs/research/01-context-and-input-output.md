# Context engineering and input output mapping

Experiment 1 asks whether an agent benefits from a task-specific map linking
available sources, extracted evidence, requirements, and expected deliverables.
The experiment is inspired by Obsidian and Graphify, without requiring either
application. See the [research index](README.md) for evidence labels and scope.

## C01 Effective context engineering for AI agents

[Anthropic article, 29 September 2025](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents).
Review scope: context definition, agentic search, and just-in-time retrieval.

**Evidence.** The article treats context as information curated throughout an
agent's execution. It describes retaining lightweight references and loading
details when needed rather than placing the entire corpus in the prompt.

**Boundary.** This is implementation guidance, not a PLE ablation. It does not
establish that shorter context always performs better.

**Path hypothesis.** A compact source catalog with page or sheet references may
reduce repeated exploration without forcing full upfront extraction. Compare
against the same model using ordinary file tools.

## C02 A New Document Summary Index for LLM powered QA Systems

[Jerry Liu, LlamaIndex, 8 May 2023](https://www.llamaindex.ai/blog/a-new-document-summary-index-for-llm-powered-qa-systems-9a32ece2f9ec).
Review scope: retrieval motivation and document-summary indexing design.

**Evidence.** The article indexes document summaries for document selection,
then connects selected documents to their underlying content. It addresses the
loss of global document context in isolated chunks.

**Boundary.** A summary can omit a binding exception, footnote, or revision.
Retrieval quality does not establish correctness of the downstream answer.

**Path hypothesis.** Test a document catalog as a lower-complexity comparator for
an explicit graph. Critical values should resolve to original evidence rather
than relying on summaries alone.

## C03 From Local to Global A GraphRAG Approach to Query Focused Summarization

[Edge et al., arXiv v2, 19 February 2025](https://arxiv.org/html/2404.16130v2).
Review scope: workflow, global-question evaluation, and stated task setting.

**Evidence.** The method extracts entities and relationships, forms communities,
and uses community summaries to answer broad questions over large text corpora.
Its reported gains concern global sensemaking and answer comprehensiveness.

**Boundary.** This does not demonstrate improved numerical or geometric PLE
correctness. Indexing and summarization also consume compute and can introduce
incorrect relationships.

**Path hypothesis.** Evaluate whether explicit cross-document links help tasks
whose answer depends on several sources. Compare graph navigation with a flat
catalog under matched budgets; do not credit visual appearance as accuracy.

## C04 Lost in the Middle How Language Models Use Long Contexts

[Liu et al., arXiv v3, 20 November 2023](https://arxiv.org/abs/2307.03172v3).
Review scope: abstract, task descriptions, and publication metadata.

**Evidence.** In multi-document QA and key-value retrieval, the tested models'
performance varies with the position of relevant information, often degrading
when evidence occurs in the middle of long contexts.

**Boundary.** The experiments use older models and specific tasks. They do not
quantify the effect for the current Flash model or prove a universal position rule.

**Path hypothesis.** Test whether targeted evidence selection protects relevant
clauses when irrelevant material increases. Keep the binding requirement and
task meaning unchanged in such stress tests.

## C05 Agentic Context Engineering Evolving Contexts for Self Improving Language Models

[Zhang et al., arXiv v3, 29 March 2026](https://arxiv.org/html/2510.04618v3).
Review scope: incremental updates, playbook representation, and ablation framing.

**Evidence.** ACE maintains structured context entries using generation,
reflection, and curation. Incremental updates seek to preserve useful details
that repeated full rewrites can discard.

**Boundary.** Evolving strategy memory differs from mapping a new task's input
files. AppWorld and domain-benchmark results do not establish transfer to PLE.
Cross-task learned content raises a separate evaluation-policy question.

**Path hypothesis.** Borrow entry-level updating for source facts, unresolved
questions, and output status within a task. Do not assume persistent hidden-task
memory or import benchmark-specific answers.

## C06 An Overview of the PROV Family of Documents

[W3C Working Group Note, 30 April 2013](https://www.w3.org/TR/prov-overview/).
Review scope: overview, entities, activities, derivation, and versioning.

**Evidence.** PROV describes representing the origins and production of data
through entities, activities, and agents. It provides a vocabulary for derivation
and attribution rather than an AI performance result.

**Boundary.** Provenance records where a claim came from; it does not make the
source or extracted claim correct. A full RDF/OWL stack is not required to test
the concept in Path.

**Path hypothesis.** Preserve file, page or sheet, location, extraction method,
and source revision for critical facts. An inferred relationship should retain
its status instead of becoming an unquestioned fact after summarization.

## C07 NASA Requirements Verification Matrix

[NASA Systems Engineering Handbook, Appendix D](https://www.nasa.gov/reference/system-engineering-handbook-appendix/).
Review scope: Appendix D and its requirement-source guidance.

**Evidence.** The appendix describes identifying requirements uniquely,
specifying their source, and defining how they will be verified.

**Boundary.** This is systems-engineering guidance, not an AI method or a rule
that PLE requirements must literally contain the word "shall." Binding prose
requires interpretation in its task context.

**Path hypothesis.** Map each applicable requirement to a planned output and
verification method. Keep applicable, inapplicable, conflicting, and unresolved
clauses distinguishable. File presence alone cannot establish requirement coverage.

## C08 Graphify project documentation

[Graphify Labs repository](https://github.com/Graphify-Labs/graphify), checked
17 November 2026. Review scope: README feature descriptions and edge provenance.

**Evidence.** The project describes queryable cross-file graphs and labels edges
as extracted or inferred. Document and media processing uses a semantic model
pass; deterministic code parsing is a different path.

**Boundary.** Token savings and correctness claims in project material are not
independent PLE evidence. A graph extracted from a document can reproduce the
same reading error as its model.

**Path hypothesis.** Borrow navigable links and explicit relationship status.
Evaluate these principles without assuming a particular product or copying its
full dependency stack.

## Questions worth testing

1. Does a source catalog already provide most of the benefit?
2. Do cross-file links improve evidence coverage beyond the catalog?
3. Does a requirement-to-output map reduce missing or inconsistent deliverables?
4. Does mapping overhead exceed saved searching on small tasks?
5. Can critical facts still be traced to original evidence after context updates?

These are separate hypotheses. A single combined change would not identify
which representation, retrieval policy, or output checklist caused an improvement.
