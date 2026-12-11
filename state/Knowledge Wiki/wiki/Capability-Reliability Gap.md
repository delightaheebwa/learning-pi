<!-- provenance: status=synthesis | source=raw/sources/2026-12-10 - handwritten-notes - aposd-ch1-transformers-llm-agent-builders.md ("LLMs for Agent Builders", Lecture 2, p. 6) | verified-by=— | date=2026-12-10 -->
# Capability-Reliability Gap

**Insight:** **capability** is what a model can do on its best attempt; **reliability** is what it does across attempts. They improve at different rates, and the gap between them is where agent systems live — a task solved 95% of the time is a demo, and a task solved 95% of the time is a 50% failure rate after ten dependent steps.

## The claim

The lecture's statement, as noted:

> "The Capability-Reliability Gap: While models are becoming more accurate in performance, the improvement doesn't automatically translate to increased reliability in real world scenarios."

- Capability benchmarks measure **the outcome of one attempt** on a curated task. Reliability is a property of the **distribution of attempts** in the world.
- The gap is not a claim that models are bad. It is a claim that a monotone curve in capability does not imply a monotone curve in reliability, because the two are measured against different things — and because the world's distribution is not the benchmark's.
- **Error compounding is the multiplier.** The lecture lists "Reliability: errors compound in agent setup" first among the challenges of building agents: in a loop of `n` dependent steps, per-step reliability `r` gives `rⁿ` end-to-end. This is why a 2% per-step miss is fatal at 20 steps and invisible at 2.

## Three metrics (as the lecture defines them)

> "According to [Princeton?] researchers, there reliability can be defined by 3 key metrics"

⚠️ **Attribution is uncertain in the notes** — the institution is marked "[Princeton?]" by the transcriber. The three definitions are the learner's transcription; do not cite the attribution onward without the source article.

| Metric | The question it asks | What breaks it |
|---|---|---|
| **Consistency** | "Will you get the same outcome?" | sampling variance, non-determinism in tool/route selection, unstable retrieval |
| **Robustness** | "How do the agents respond to small, irrelevant or slightly adversarial perturbations?" | any input the harness did not anticipate; a reworded instruction, a stray newline, an injected sentence |
| **Predictability** | "When the agent fails, is the failure due to understandable reasons, and is the agent's behavior legible and recoverable?" | silent failure, unexplainable state, no trace to roll back from |

- The three are **not** three flavours of accuracy. Consistency asks about the spread, robustness asks about the boundary, predictability asks about the *failure mode* — whether a human can see it and recover.
- **Predictability is the odd one and the most useful.** It is not a claim about correctness at all: an agent that fails loudly at a known stage is more valuable than one that succeeds by an unrepeatable route.
- They map onto different harness designs: consistency needs repeated runs, robustness needs perturbation sets, predictability needs traces. A single task-success score measures none of the three.

## The harness is the other half

> "Harness audit: Harness Audit Bench shows that while agents may perform well at task completion, their performance on harness safety is significantly lower."

- The discriminating point: **task completion and harness safety are different axes**, and agents score well on the first while scoring badly on the second. The scaffold around the model — the harness — is where safety is decided, and it is not validated by the task benchmark.
- Same structure as the schema/truth split in [[Structured Outputs (JSON contract)]]: the thing being measured (did the task finish?) is not the thing that matters (was it safe to let it finish?).
- The lecture's closing bullets, as noted: "Lack of collaboration awareness and overstepping agency" — an agent that does more than it was asked, or fails to notice it is one of several actors.

## The other four challenges (context for this page)

The lecture's list of what makes agents hard, each of which is a *reliability* problem wearing a different name:

- **Training:** sparse reward, long horizon, expensive rollouts — credit assignment over a trajectory is the hard part, not the model.
- **Long horizon:** "context grows and drifts" — the state the agent reasons from degrades as the run extends, so capability at step 1 is not capability at step 50.
- **Safety:** "task scope + safe behavior" — scoping the authority an agent has (see [[Tool Use — Anatomy of a Call]] stage 4).
- **Evaluation:** "what and how to evaluate" — without a harness, reliability is unfalsifiable, which is the same argument as [[Prompt Engineering]]'s missing-ruler problem.

## Failure regime

- **A closed, checked task:** for a single deterministic call with a validator, per-step reliability is high and the horizon is one, so the gap is small. Invoking "agents are unreliable" there is a category error.
- **The gap is not closed by capability alone.** Waiting for a better model is a strategy that improves the best attempt; the metrics above are about the distribution, and they respond to harness work (retries with checks, sandboxes, traces) rather than to scale.
- **Over-reading predictability:** legible failure is not a substitute for success. A trace that explains every mistake is still a system that makes them.

## From the learner's notes (verbatim, 2026-12-10)

> - "The Capability-Reliability Gap: While models are becoming more accurate in performance, the improvement doesn't automatically translate to increased reliability in real world scenarios."
> - "Consistency: Will you get the same outcome?" · "Robustness: How do the agents respond to small, irrelevant or slightly adversarial perturbations?" · "Predictability: When the agent fails, is the failure due to understandable reasons, and is the agent's behavior legible and recoverable?"
> - "Harness audit: Harness Audit Bench shows that while agents may perform well at task completion, their performance on harness safety is significantly lower."

## Sources

- `raw/sources/2026-12-10 - handwritten-notes - aposd-ch1-transformers-llm-agent-builders.md`, p. 6. The "Princeton?" attribution and the Harness Audit Bench name come from the learner's transcription and are **not** independently verified here.
