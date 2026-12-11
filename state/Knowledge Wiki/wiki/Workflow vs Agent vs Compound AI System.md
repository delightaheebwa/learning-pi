<!-- provenance: status=synthesis | source=raw/sources/2026-12-10 - handwritten-notes - aposd-ch1-transformers-llm-agent-builders.md ("LLMs for Agent Builders", Lecture 2, p. 8) | verified-by=— | date=2026-12-10 -->
# Workflow vs Agent vs Compound AI System

**Insight:** the dividing line is **who decides the sequence of steps**. In a **workflow**, code fixes the steps and the model fills them. In an **agent**, the model decides the steps. A **compound AI system** is a third, orthogonal category: it is about *what components* the system is built from, not about who is driving.

## The claim

The learner's three lines (p. 8):

> - "Workflow: code fixes the steps (e.g. [Anthropic?], AlphaCodium 2)"
> - "Agent: the LLM decides the steps (e.g. ReAct-agent)"
> - "Compound AI systems combine systems which control LLMs with other components e.g. MCP, RAG"

The bidirectionality on the third line is deliberate and easy to misread: the components are controlled **by** the surrounding system — "systems which control LLMs with other components".

## The discriminator

| | Who picks the next step | Determinism | Where failure is localised |
|---|---|---|---|
| **Workflow** | code | high — same input, same path | the fixed stage that broke |
| **Agent** | the model | low — the path itself is sampled | the decision that took the wrong branch |
| **Compound AI system** | orthogonal question: built from several components (retriever, tools, controllers) | depends on which of the two architectures hosts it | the component, not the architecture |

- **The categories overlap, and that is not a defect in the taxonomy.** RAG is a compound system (retriever + generator) *and* a workflow (fixed steps) — see [[RAG as a Workflow]]. An agent with tools is a compound system too. So "compound" does not sit on the workflow↔agent axis; it answers "how many parts?" while the axis answers "who drives?".
- The distinction is **not** "simple vs complex" and not "old vs new". AlphaCodium is a workflow that is far more elaborate than many agents; a two-step agent with one tool is simpler than either.

## Why the distinction is load-bearing

- **It tells you where reliability comes from.** A workflow's reliability is a product of its stages' reliabilities, each measurable in isolation. An agent's reliability includes the reliability of the *planning* step, which is sampled — which is why the reliability metrics in [[Capability-Reliability Gap]] bite much harder on agents, and why error compounding scales with horizon rather than with code size.
- **It tells you what to do when it breaks.** "The agent did the wrong thing" is diagnosable only by knowing whether any component ever chose — otherwise you are debugging a decision that did not happen. This is the same move as [[Agent Three Layers (system, data, evals)]]'s which-layer question.
- **The escalation is deliberate, not a default.** Starting with a workflow and adding agency only where the branch cannot be enumerated in advance is a design position the lecture implies by listing both: you buy flexibility with variance, and you should know which you are buying.
- **Compound-ness buys capability per component, at the price of a new interface.** Every added component (MCP server, retriever, tool) is a boundary that can be misused — the anatomy in [[Tool Use — Anatomy of a Call]] is what keeps that boundary honest.

## Failure regime

- **Agent where the steps are known:** the model is asked to re-derive a fixed procedure at every run. You pay sampling variance for creativity you do not need, and the same task passes today and fails tomorrow.
- **Workflow where the steps are not enumerable:** the task needs a branch nobody wrote — then the workflow silently does the wrong thing with high confidence, which is worse than failing.
- **"Compound" as a virtue claim:** being a compound system is a structural fact, not an achievement. An MCP-connected RAG stack made of weak components is a compound system and a bad one.
- **Unbounded escalation:** moving to agency to fix reliability is self-defeating — agency adds the variance the work was trying to remove.

## From the learner's notes (verbatim, 2026-12-10)

> - "Workflow: code fixes the steps (e.g. [Anthropic?], AlphaCodium 2)"
> - "Agent: the LLM decides the steps (e.g. ReAct-agent)"
> - "Compound AI systems combine systems which control LLMs with other components e.g. MCP, RAG"

## Sources

- `raw/sources/2026-12-10 - handwritten-notes - aposd-ch1-transformers-llm-agent-builders.md`, p. 8. The "Anthropic?" reading is uncertain in the source note and is left marked.
