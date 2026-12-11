<!-- provenance: status=synthesis | source=raw/sources/2026-12-10 - handwritten-notes - aposd-ch1-transformers-llm-agent-builders.md ("LLMs for Agent Builders", Lecture 2, p. 8) | verified-by=— | date=2026-12-10 -->
# Agent Memory Types

**Insight:** "memory" in an agent is not one store, it is three different **questions** that a system has to answer from outside the context window: *what happened* (episodic), *what is true* (semantic), *what to do* (procedural). They differ in what is written, how it is retrieved, and — critically — where it has to live for the behaviour to actually change.

## The table

The learner's transcription (p. 8):

| Type by content | Definition | Example |
|---|---|---|
| **Episodic memory** | Store experience trace (logs) | Generative Agents (Park et al, 2023) |
| **Semantic memory** | Store knowledge / facts / events | (Park et al, 2023) |
| **Procedural memory** | Store skills | Voyager (Wang et al, '23) |

Annotation on the source, not a correction of it: the semantic row's "facts/events" overlaps the episodic row's "trace". The clean cut is that **episodic records what this agent did and saw on this run** (a dated trace, retrievable as experience) while **semantic records what is true independent of any run** (a fact you could state without naming who observed it). The lecture's own examples put both in the Generative Agents paper, which is exactly why the boundary needs stating.

## Why the three are not interchangeable

- **Episodic memory is retrieval over the agent's own past.** Its value is *specificity*: "last time this endpoint 500'd, the fix was X". Its hazard is that it is a sample of one — the same small-sample/full-weight structure that shows up in [[Personal Experience Shapes Financial Beliefs]] and, if it is retrieved without a currency check, in [[RAG as a Workflow]]'s stale-corpus failure.
- **Semantic memory is the RAG shape.** A store of facts, embedded and retrieved into the prompt. This is the row that a plain retrieval pipeline already implements, which is why "we added memory" often means "we added semantic memory and nothing else".
- **Procedural memory is the one that cannot be done with a prompt.** A *skill* is a policy: a compressed way of acting that survives the context window. Written as text it competes for attention with everything else and can be ignored; written into weights (fine-tuning / tool code) it changes behaviour by construction. Voyager's skills are code — executable, composable, callable — which is the clean instance of "procedural memory that is not a paragraph".
- The taxonomy is borrowed from cognitive psychology (episodic vs semantic is Tulving's split; procedural is a distinct system) — the lecture's contribution is operational, not the naming.

## The discriminator to hold

Ask: **does this memory change what the agent knows, or what it does?**

- Changing what it knows ⇒ a store read at inference time (episodic or semantic). Cheap, editable, forgettable, and it can be ignored.
- Changing what it does ⇒ the behaviour has to be re-presented in the decision loop every time — as executable tooling, or in the parameters. Expensive, sticky, and it cannot be ignored.

A system that writes a "lesson learned" as a semantic fact and hopes it changes behaviour is the canonical mistake this page exists to name.

## Failure regime

- **Single-session, closed task:** all three are overhead. If nothing outlives the run, memory is a store that can only go stale.
- **Memory as unbounded append:** storing every trace degrades retrieval (noise grows faster than signal) and eventually crowds the context — the "context grows and drifts" problem in [[Capability-Reliability Gap]].
- **Procedural memory faked with prompts:** writing a skill into a system prompt is not storing a skill; it is restating an instruction, and it competes with the task for context. Whether it is honoured is then a robustness question, not a memory one.

## From the learner's notes (verbatim, 2026-12-10)

> "| Type by content | Definition | Example |" — Episodic: "Store experience trace (logs)" / Generative Agents (Park et al, 2023); Semantic: "Store knowledge/facts/events"; Procedural: "Store skills" / Voyager (Wang et al, '23)

## Sources

- `raw/sources/2026-12-10 - handwritten-notes - aposd-ch1-transformers-llm-agent-builders.md`, p. 8 (table transcribed; the top-margin citation fragment on that page — "may enable (capabilities) — directed agents (Park et al? 2025?) — Gorilla (Patton?)" — is partially legible and is **not** relied on here).
