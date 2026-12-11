<!-- provenance: status=synthesis | source=raw/sources/2026-12-10 - handwritten-notes - aposd-ch1-transformers-llm-agent-builders.md ("LLMs for Agent Builders", Lecture 2, p. 4) | verified-by=— | date=2026-12-10 -->
# Decoding Strategies (top-k, top-p, beam)

**Insight:** the model gives a distribution; decoding is the separate decision of **how to collapse it into one token**. Greedy takes the maximum, top-k keeps a fixed *count* of candidates, top-p keeps a fixed *mass*, and beam search keeps several whole prefixes — four answers to the same question, each buying a different thing with the same currency (the probability mass it refuses to consider).

## The claim

The learner's list, with the reason attached:

> "When sampling, we don't always have to pick the next likely token. There are different sampling (decoding) strategies: e.g. Greedy, Nucleus (top p), top k, beam search. — top p: sample from top x% ; top k: sample from top n tokens — allows us to explore what could come after multiple possible first tokens"

The motive clause is the important one. Deterministic decoding explores nothing: if the first token is chosen from a single point, every continuation after it is fixed too. Sampling is how a system gets to *try* several openings.

## The four, and what each actually fixes

| Strategy | Rule | What it fixes | What it costs |
|---|---|---|---|
| **Greedy** | take `argmax` at each step | nothing — fully deterministic | no exploration; self-reinforcing loops, bland or repeating text |
| **Top-k** | keep the `k` highest-probability tokens, renormalise, sample | a **count** | the count is wrong exactly when the distribution changes shape: k=50 on a flat distribution keeps junk; k=50 on a sharp one keeps near-certainty and wastes the knob |
| **Top-p (nucleus)** | keep the smallest set whose cumulative probability reaches `p`, renormalise, sample | a **mass** | the set size floats with context — sharp distributions get 1–2 candidates, flat ones get dozens; that adaptivity is the point |
| **Beam search** | keep `b` partial sequences, expand each, prune to the best `b` by summed log-prob | **sequence**-level search | `b×` compute and memory; optimises the product, which is a poor proxy for quality on open-ended text (it gravitates to safe, repetitive continuations) |

- **Top-k vs top-p is the discriminator worth holding.** Both truncate the tail; top-k truncates by *rank*, top-p by *mass*. "Which is better" is the wrong question — top-p is the more natural knob when you care that the retained set carries, say, 95% of the mass, which is why it became the default for open-ended generation.
- **Beam search is a different kind of object.** The first three discard alternatives *inside* one step; beam search keeps alternatives *across* steps. It is the only one of the four that targets the joint probability `P(t_1…t_n)` from [[Autoregressive Token-Sequence Probability]] rather than the per-step conditional — and it is still approximate, because the prune at each step can drop the eventual winner.
- **Temperature is the neighbouring knob** (not in the notes): it reshapes the distribution *before* any truncation, so it composes with all four rather than replacing them.

## Why this is an engineering decision, not a preference

- **The choice is downstream of the task.** Structured output wanted near-determinism, so constrained decoding + low temperature; creative writing wants diversity, so nucleus sampling. The same weights, different products — see [[Constrained Decoding (parser-state masking)]] for what happens when a *grammar* rather than a policy makes the choice.
- **It explains two opposite complaints about the same model.** "It repeats itself" is a greedy/beam symptom; "it makes things up" is a high-entropy sampling symptom. Neither is a claim about the model's knowledge.
- **Agents feel it as variance.** A tool-calling loop that works at greedy decoding but flakes under sampling is showing that its reliability was a property of the decoding policy, not of the model — directly relevant to the consistency metric in [[Capability-Reliability Gap]].

## Failure regime

- **Greedy on open-ended generation:** degenerate repetition, and hard failure on tasks that need a first step which is locally *not* the maximum (a multi-step plan, a proof).
- **Top-k with a context-dependent distribution:** the count cannot adapt, so it either admits junk or cuts good alternatives. This is the reason nucleus sampling displaced it.
- **Beam search on open-ended text:** high joint probability is not quality. The classic result is blandness — the highest-probability sequence is the safest one — and the advantage decays as outputs lengthen.
- **Any of them with an unreliable score:** truncation decisions inherit the model's calibration. A wrongly confident token survives every filter that is not a hard constraint.

## From the learner's notes (verbatim, 2026-12-10)

> - "When sampling, we don't always have to pick the next likely token. There are different sampling (decoding) strategies: e.g. Greedy, Nucleus (top p), top k, beam search.
>   - top p: sample from top x% ; top k: sample from top n tokens
>   - allows us to explore what could come after multiple possible first tokens"

## Sources

- `raw/sources/2026-12-10 - handwritten-notes - aposd-ch1-transformers-llm-agent-builders.md`, p. 4. The table's mechanism columns beyond the learner's two definitions are standard synthesis. Related: [[Sampling from a Language Model]] (the sampling loop these strategies plug into, now enriched with this section), [[Autoregressive Token-Sequence Probability]], [[Softmax Function]], [[Constrained Decoding (parser-state masking)]].
