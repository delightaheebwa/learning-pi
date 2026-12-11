<!-- provenance: status=synthesis | source=raw/sources/2026-12-10 - handwritten-notes - aposd-ch1-transformers-llm-agent-builders.md (p. 3 step 7 + the fragmentary p. 7) | verified-by=— | date=2026-12-10 -->
# Residual Connection (gradient flow)

**Insight:** a residual connection makes each block learn a **correction to its input** instead of a replacement for it — `y = x + f(x)`. That single `+` does two different jobs at once: it keeps the identity path open so gradients can reach early layers without passing through every non-linearity (the training problem), and it lets "do nothing" be the default behaviour of a block, which is what makes depth safe to add (the design problem).

## What the notes actually say

From the attention walkthrough (p. 3, step 7):

> "Residual connection: We add the original input we had before the attention calculations to the attention output. It helps information and gradients flow through the network."

From the rotated continuation page (p. 7), only fragments are legible:

> "… during training, making deep networks easier to train … has a … some … new term approach, but lots … early to inform other already had …"

⚠️ **Page 7 is largely illegible.** The fragments are consistent with the standard residual/early-information story (deep networks are easier to train when a block can pass its input through unchanged, and early-layer features stay reachable by later layers), but that reading is **inference from fragments, not a transcription**. The name "Burrell" appears at the top of the page. If the learner supplies the article, this section should be enriched and the fragments quoted properly.

## The mechanism

- **Forward pass:** the block's output is `x + f(x)`. The identity term is exact — no weights, no sampling — so the input is *always* available downstream, however the block behaves.
- **Backward pass:** `∂y/∂x = I + ∂f/∂x`. The identity term means the gradient of the loss with respect to early activations always contains a direct copy of the gradient arriving later. Without it, the only path back is through the product of every layer's Jacobian, which is exactly the product that shrinks toward zero (or blows up) with depth — see [[Vanishing & Exploding Gradients]] and [[Backpropagation]].
- **The design reading (the part that is easy to miss):** `f` only has to learn the *delta*. If a block is not useful, the cheapest thing it can learn is `f ≈ 0`, i.e. identity. Depth therefore becomes a benign default rather than a gamble: extra layers can be neutral, whereas a plain stack of layers forces every added layer to actively preserve the useful signal.
- **Named for what it does to the network's shape:** the identity path is why "residual" and "skip" get used interchangeably — the path skips the block, and what the block contributes is the residue.

## Failure regime

- **Not a fix for depth at any cost.** Residuels keep gradients flowing but do not create representational capacity; a very deep residual net can still underperform a shallower one on a task that never needed the depth.
- **The identity path can dominate.** If the residual stream is much larger in magnitude than `f`'s contribution, the block's effect disappears into the sum — the same scale problem that motivates normalisation in the block.
- **Where it does not transfer:** the argument is about *optimisation of deep compositions*. It says nothing about non-compositional failure modes (bad data, a wrong loss), so "add a skip connection" is not a general repair.

## Cross-links in this wiki

- [[Vanishing & Exploding Gradients]] — the phenomenon the identity path mitigates.
- [[Backpropagation]] / [[Chain Rule for Neural Networks]] — the product-of-Jacobians machinery the `+ I` term survives.
- [[Attention Layer (decoder-only Transformer)]] — where the residual is applied in a transformer block, wrapped around the attention sublayer (and, in practice, around the feed-forward sublayer too).

## Sources

- `raw/sources/2026-12-10 - handwritten-notes - aposd-ch1-transformers-llm-agent-builders.md` — p. 3, step 7 (verbatim quote above) and p. 7 (fragmentary). Page 5 and page 7 are flagged in the source note as largely illegible; **the gradient-flow derivation here is standard synthesis, not the learner's transcription.**
