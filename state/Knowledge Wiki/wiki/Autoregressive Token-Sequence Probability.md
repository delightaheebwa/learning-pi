<!-- provenance: status=synthesis | source=raw/sources/2026-12-10 - handwritten-notes - aposd-ch1-transformers-llm-agent-builders.md ("LLMs for Agent Builders", Lecture 2, p. 4) | verified-by=— | date=2026-12-10 -->
# Autoregressive Token-Sequence Probability

**Insight:** a language model does exactly one thing — it returns a distribution over the next token — and the probability of a whole string is just that operation applied repeatedly and **multiplied**. The chain rule makes the product exact rather than an approximation, which is why every downstream number in LLM work (loss, perplexity, sampling, beam scores) is a manipulation of this same product.

## The claim

The learner's line for it, with the worked example attached:

> "Probability of a sequence of tokens = Product from the first to last token of the probability of the current token given the previous tokens."

$$P(t_1,\dots,t_n) = \prod_{i=1}^{n} P(t_i \mid t_1,\dots,t_{i-1})$$

The three-term example from the lecture:

| Step | Conditional | Value |
|---|---|---|
| `P(the)` | start of sequence | 0.372 |
| `P(claw \| The)` | after "The" | 0.001 |
| `P(are \| The, claw)` | after "The claw" | 0.840 |

- The product is `0.372 × 0.001 × 0.840 ≈ 3.1 × 10⁻⁴`.
- The point of the column, not the arithmetic: **one unlikely token sinks the sequence.** A chain that is locally confident at every step is still a tiny joint probability, and a single 0.001 step costs more than four 0.9 steps.
- The lecture's closing line, as noted: *all the LLM does is produce this.* Nothing in the model knows about "sentences", "facts" or "tasks" — those are patterns in which strings get high product.

## Why the log form is the working form

> "In practice we typically take the sum of the log of probabilities instead for numerical stability."

- Products of probabilities underflow fast: 100 tokens at a modest 0.01 each is already `10⁻²⁰⁰`, past the range of a float32 and close to the floor of a float64. Sums of logs stay in a comfortable range, where the value is also easier to compare.
- Same numbers in log₁₀: `−0.43 + (−3.00) + (−0.08) = −3.51`, and `10^−3.51 ≈ 3.1 × 10⁻⁴` — identical answer, no underflow. Any base works; the base only decides the unit (bits vs nats), which is the whole content of [[Bits vs Nats]].
- The product form and the log form differ in **representation, not in meaning**. Every time a loss is written as a sum of negative log-likelihoods, it is this product being maximised under a monotone transform — see [[Negative Log-Likelihood (NLL)]], [[Cross-Entropy from NLL]] and [[Perplexity]].

## Consequences worth holding

- **Length is not free.** A raw log-probability sum is monotonically decreasing in sequence length, so comparing two strings by unnormalised log-prob prefers the shorter one. Perplexity fixes this by dividing by the token count — [[Perplexity]] is exactly this product, normalised and exponentiated.
- **Generation is the same function read the other way.** Training maximises the product of the observed conditionals; sampling walks the product one factor at a time, re-running the model on its own output. That identity is what makes [[Sampling from a Language Model]] possible — the interface is always "given context, give me `P(next token)`".
- **The conditionals are the unit of score.** Any decoding strategy (greedy, top-k, top-p, beam) is a rule for choosing among the factors — see [[Decoding Strategies (top-k, top-p, beam)]].
- **Where the stack sits.** The lecture's opening frame, as noted: **LLM engineering → LLM adaptation → LLM applications** — the same next-token function, with more of the surrounding system fixed at each layer. This page's claim is the bottom layer's entire content.

## Failure regime

- **The product is exact only relative to the model's own distribution.** It is not a probability over "true" strings; a model can assign `3 × 10⁻⁴` to a sentence that is false and a larger value to one that is nonsense. Nothing here is a truth signal.
- **Greedy reading of the product misleads on long outputs.** The most probable *full* sequence is not the sequence of per-step maxima, and the gap between them grows with length — the reason beam search exists at all, and the reason it still fails past a horizon.
- **Underflow is a real bug, not a nit.** Comparing sequences by raw product in float32 silently saturates to 0 for ordinary long strings; any implementation that ranks candidates must sum logs.

## From the learner's notes (verbatim, 2026-12-10)

> - "LLM Stack: LLM Engineering → LLM Adaptation → LLM Applications"
> - "Probability of a sequence of tokens = Product from the first to last token of the probability of the current token given the previous tokens."
> - "Note: In practice we typically take the sum of the log of probabilities instead for numerical stability."

## Sources

- `raw/sources/2026-12-10 - handwritten-notes - aposd-ch1-transformers-llm-agent-builders.md`, p. 4. The lecture itself was not fetched; the numbers are the learner's transcription and are marked in the source note as partially legible marginal working.
