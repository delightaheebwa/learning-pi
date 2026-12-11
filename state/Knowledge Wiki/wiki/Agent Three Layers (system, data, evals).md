<!-- provenance: status=synthesis | source=raw/sources/2026-12-10 - handwritten-notes - aposd-ch1-transformers-llm-agent-builders.md ("LLMs for Agent Builders", Lecture 2, p. 8) | verified-by=— | date=2026-12-10 -->
# Agent Three Layers (system, data, evals)

**Insight:** agent engineering splits into three layers — **the system** (architecture), **the data** (examples, demonstrations, context) and **the evals** (the metric) — and the layers exist to answer one diagnostic question: when an agent misbehaves, **which layer is at fault?** Without the split, every failure looks like "the model is bad", and the default repair becomes rewriting the architecture, which is the most expensive layer and the least likely culprit.

## The claim

The learner's structure (p. 8):

> "Agents: Three Layers. Agent engineering can be divided into:
> 1) The system (architecture design etc.)
> 2) The data (train examples, demonstration, context)
> 3) The evals (+ the metric) — evaluate where [things go wrong]"
>
> "When agents aren't doing well or working as expected, a good question to ask is: which layer has the problem?"

## What each layer owns

| Layer | Owns | Typical repair | Cost of being wrong |
|---|---|---|---|
| **System** | architecture: the loop, the tool route, the orchestration, the scaffolds | restructure the pipeline / add a step | expensive, and it rebuilds everything downstream |
| **Data** | train examples, demonstrations, the **context** handed to the model | add a demo, a schema, a retrieved document, a clearer tool description | cheap, reversible, immediately testable |
| **Evals** | the metric and the harness that computes it | write the item, fix the scorer, add the perturbation set | **nothing can be localised without it** |

- The three are ordered by **cost of the repair**, not by importance: the cheap layers are the ones to check first, and the eval layer is a precondition for checking anything.
- **"Context" sits in the data layer**, not the system layer — which is why the answer to many agent failures is "it never saw the thing it needed", not "the loop is wrong". The lecture's own challenge list supports that: "context grows and drifts" is a data-layer failure that produces a system-looking symptom.
- **The eval layer is the one people skip**, and skipping it converts the question back into taste. Same argument as [[Prompt Engineering]]'s missing ruler: a harness holding expected and actual outputs is what makes "is this better?" a measurement instead of an opinion.

## Why the diagnostic question is load-bearing

- **Failures are asymmetric across layers.** A system-layer bug shows up as a wrong *sequence* of actions (plausible steps, wrong order). A data-layer bug shows up as a confident answer that *never had the input*. An eval-layer bug shows up as a disagreement with no visible cause. Naming the layer names the symptom class.
- **It stops the expensive default.** The most common over-repair in agent work is rewriting the orchestration to fix what one demonstration or one missing context field would have fixed.
- **It composes with the reliability metrics.** "Which layer" localises; [[Capability-Reliability Gap]]'s three metrics characterise. A consistency problem and a robustness problem are different layers as often as they are different models.
- **It is the same triage as the workflow/agent question.** If the steps are fixed by code ([[RAG as a Workflow]]), the system layer is small and the data layer carries the weight; the more the model decides, the more the system layer matters — see [[Workflow vs Agent vs Compound AI System]].

## Failure regime

- **A single call, one output, an obvious failure:** the three-layer split is overhead. If one prompt produces a wrong string and you can see why, "which layer" is not the question.
- **The taxonomy does not tell you *what* to change.** It localises; it does not design. "It's the data layer" is a diagnosis, and adding a demonstration that does not represent the failure is a data-layer change that fixes nothing — the diagnostic only pays off with the perturbation thinking from the reliability metrics.
- **Evals can be the thing that is wrong.** A harness whose items do not match the world produces a confident, calibrated, wrong verdict — the observability layer is itself a system that can fail silently.

## From the learner's notes (verbatim, 2026-12-10)

> - "Agents: Three Layers. Agent engineering can be divided into:
>   1) The system (architecture design etc.)
>   2) The data (train examples, demonstration, context)
>   3) The evals (+ the metric) — evaluate where [things go wrong]
> - When agents aren't doing well or working as expected, a good question to ask is: which layer has the problem?"

## Sources

- `raw/sources/2026-12-10 - handwritten-notes - aposd-ch1-transformers-llm-agent-builders.md`, p. 8. Related: [[Capability-Reliability Gap]], [[Prompt Engineering]], [[RAG as a Workflow]], [[Workflow vs Agent vs Compound AI System]].
