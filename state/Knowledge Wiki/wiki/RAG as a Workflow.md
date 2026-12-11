<!-- provenance: status=synthesis | source=raw/sources/2026-12-10 - handwritten-notes - aposd-ch1-transformers-llm-agent-builders.md ("LLMs for Agent Builders", Lecture 2, pp. 6, 8) | verified-by=— | date=2026-12-10 -->
# RAG as a Workflow

**Insight:** retrieval-augmented generation is a **workflow**, not an agent — the steps (embed, retrieve, insert, generate) are fixed by code, and the LLM only fills the last one. Writing it down that way is the whole point of the note's exclamation mark: RAG is a *pipeline with a model in it*, and its reliability is therefore the pipeline's, not the model's.

## The claim

The lecture's line, as noted (p. 6), is four words:

> "RAG is a workflow!"

The same lecture classifies it again later (p. 8) as an example of a **compound AI system** — "systems which control LLMs with other components e.g. MCP, RAG". Both are true and they are not in conflict: RAG is a *compound* system because it wires a retriever and a generator together, and it is a *workflow* because the wiring is fixed. See [[Workflow vs Agent vs Compound AI System]] for why that distinction is the load-bearing one in this lecture.

## The pipeline, stated plainly

1. **Index** — the corpus is chunked and each chunk is embedded into a vector ([[Word Embeddings (nn.Embedding)]] is the same idea at the token scale).
2. **Retrieve** — the query is embedded in the same space and the top-k chunks are selected by similarity, typically cosine ([[Cosine Similarity]]).
3. **Insert** — the retrieved chunks are pasted into the prompt as context.
4. **Generate** — the model answers with the chunks in front of it.

Every arrow is code. Nothing in that list consults the model about *what to do next*, which is exactly what separates it from an agent in [[Workflow vs Agent vs Compound AI System]].

## Why the label matters

- **Reliability is inherited from the pipeline.** If retrieval misses the chunk that answers the question, no amount of model quality recovers it; the model will answer confidently from its parameters instead. The failure is upstream of anything the LLM could have "decided".
- **It describes where the ground truth lives.** In a workflow you can point at the stage that broke — index, retrieval, prompt, generation. That is the same diagnostic move as the three-layer split in [[Agent Three Layers (system, data, evals)]]: ask which component, not "why is the AI dumb".
- **It sets the comparison with fine-tuning.** RAG changes what is *in front of* the model at inference; fine-tuning changes the model's parameters. Facts that change daily belong on the retrieval side; behaviour and format belong on the parameter side. Conflating them is a common and expensive misdiagnosis.
- **Retrieved text is untrusted input.** Anything inserted at stage 3 is instructions-as-data, and the model has no structural way to keep the two apart — the prompt-injection hazard from [[Agent Attack Surface (fragmentary, 2026-12-10)]] arrives through this door.

## Failure regime

- **The answer is in the model, stable, and short:** RAG adds a retriever that can only miss. For a fixed, well-known fact — or for a reasoning skill rather than a fact — retrieval contributes latency and a new failure mode.
- **Multi-hop questions:** one round of top-k retrieval cannot traverse two documents; the retrieved set is chosen before the model has read anything, so it cannot be re-queried mid-answer. That limitation is precisely what a *loop* (agentic retrieval) buys, and its cost is the loss of a fixed pipeline.
- **Corpus drift:** a stale index answers yesterday's question correctly — the worst kind of failure, because the pipeline looks healthy.

## From the learner's notes (verbatim, 2026-12-10)

> - "RAG is a workflow!"
> - "Compound AI systems combine systems which control LLMs with other components e.g. MCP, RAG"

## Sources

- `raw/sources/2026-12-10 - handwritten-notes - aposd-ch1-transformers-llm-agent-builders.md`, pp. 6 and 8. The four-stage pipeline is standard synthesis of the retrieval pattern; the *classification* claim is the lecture's and is the part the learner recorded.
