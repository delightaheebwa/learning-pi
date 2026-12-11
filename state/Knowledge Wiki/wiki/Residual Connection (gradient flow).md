<!-- provenance: status=synthesis | source=raw/sources/2026-12-10 - handwritten-notes - aposd-ch1-transformers-llm-agent-builders.md (p. 3 step 7 + the fragmentary p. 7) + Knowledge Wiki/raw/sources/2026-12-11 - cs329z-lectures - intro-to-agentic-systems + llms-for-builders.md (CS 329Z `lecture02.pdf` slides 42, 56–61) | verified-by=— | date=2026-12-11 -->
# Residual Connection (gradient flow)

**Insight:** a residual connection makes each block learn a **correction to its input** instead of a replacement for it — `y = x + f(x)`. That single `+` does two different jobs at once: it keeps the identity path open so gradients can reach early layers without passing through every non-linearity (the training problem), and it lets "do nothing" be the default behaviour of a block, which is what makes depth safe to add (the design problem).

## What the notes actually say

From the attention walkthrough (p. 3, step 7):

> "Residual connection: We add the original input we had before the attention calculations to the attention output. It helps information and gradients flow through the network."

From the rotated continuation page (p. 7), only fragments are legible:

> "… during training, making deep networks easier to train … has a … some … new term approach, but lots … early to inform other already had …"

⚠️ **Page 7 is still largely illegible** — that has not changed. The fragments are consistent with the standard residual/early-information story (deep networks are easier to train when a block can pass its input through unchanged, and early-layer features stay reachable by later layers), but that reading is **inference from fragments, not a transcription**. The name "Burrell" appears at the top of the page and is **still unmatched**: "Burrell" appears **nowhere** in either of the CS 329Z decks the learner supplied on 2026-12-11, so the page's author/deck remains unidentified.

## What the lecture slides confirm (2026-12-11 enrichment)

The learner supplied both CS 329Z decks, which grounds the **architectural** half of this page (the training half is untouched — see the warning below).

**The bypass is literally drawn (slide 42, "Attention Layer").** The slide labels the path in red as `Residual Connection`: a line that leaves the post-LayerNorm input, runs up the *outside* of the whole attention computation (past `W_Q/W_K/W_V`, the score product, the mask, `Softmax(… ÷ √d_k)`, and the `× V` mix), and merges at a circled `+` with the attention output before `W_O`. So the diagram matches the notebook's reading — **a block can pass its input through unchanged** — and it also fixes *where* the sum happens: after the attention sublayer, before the output projection.

**The residual sits inside a stack (slides 56–59, "Decoder-only Transformer").** Built up over four slides: token embeddings (`The class was about`) → `Layer Norm(` → **`Transformer Block` × N** → `Layer Norm(` → `LM Head` → `Softmax(`. Two consequences the diagram makes plain:

- **`× N` is why the residual has to work.** Depth is not one block, it is a block repeated; a mechanism that only helped a single layer would not save a 60-block stack.
- **The identity path and the LayerNorm are co-located.** Each block normalises its input *first*, then splits (residual bypass vs projections) — which is why the page's failure regime below ("the identity path can dominate") is a statement about *relative scale*, and LayerNorm is the knob that keeps that scale in range.

**The trade the architecture is paying for (slide 61, "Attention vs Recurrence").** The deck's complexity table gives self-attention `O(n² · d)` complexity per layer but **`O(1)` sequential operations**, against a recurrent layer's `O(n · d²)` complexity and **`O(n)` sequential operations**. The slide's own callouts: *"O(1) Sequential Operations is a huge deal for parallel training on GPUs!"* and *"O(n²) Sequence length means long context becomes expensive."*

This is a **scope correction worth recording**: the residual connection buys trainability of a *deep* stack, and the stack is trainable in parallel *because* attention has `O(1)` sequential depth. Depth is no longer paid for in sequential time the way recurrence pays for it — it is paid for in `n²` context cost instead. So "residual → depth" is only half the trade; the other half is that the depth is parallel, and the bill arrives as sequence-length cost, not as a serial dependency chain.

⚠️ **What these slides do NOT say.** There is **no gradient-flow derivation, no vanishing-gradient narrative, and no "early layers stay informed" claim** anywhere in the transformer block slides. Slides 42 and 56–61 are architecture diagrams plus the complexity table. Everything below under **`## The mechanism`** and **`## Failure regime`** remains **standard synthesis, labelled as synthesis** — it is not transcription from either the notebook or the deck, and it should not be cited as though the lecture said it. The slide confirmation **upgrades only the architectural claims**: there is a bypass, it is summed back after the sublayer, and the block is repeated `N` times.

## The mechanism

- **Forward pass:** the block's output is `x + f(x)`. The identity term is exact — no weights, no sampling — so the input is *always* available downstream, however the block behaves.
- **Backward pass:** `∂y/∂x = I + ∂f/∂x`. The identity term means the gradient of the loss with respect to early activations always contains a direct copy of the gradient arriving later. Without it, the only path back is through the product of every layer's Jacobian, which is exactly the product that shrinks toward zero (or blows up) with depth — see [[Vanishing & Exploding Gradients]] and [[Backpropagation]].
- **The design reading (the part that is easy to miss):** `f` only has to learn the *delta*. If a block is not useful, the cheapest thing it can learn is `f ≈ 0`, i.e. identity. Depth therefore becomes a benign default rather than a gamble: extra layers can be neutral, whereas a plain stack of layers forces every added layer to actively preserve the useful signal.
- **Named for what it does to the network's shape:** the identity path is why "residual" and "skip" get used interchangeably — the path skips the block, and what the block contributes is the residue.

## Failure regime

- **Not a fix for depth at any cost.** Residuels keep gradients flowing but do not create representational capacity; a very deep residual net can still underperform a shallower one on a task that never needed the depth.
- **The identity path can dominate.** If the residual stream is much larger in magnitude than `f`'s contribution, the block's effect disappears into the sum — the same scale problem that motivates the pre-sublayer LayerNorm drawn on slides 42 and 56–59.
- **Depth is cheap in parallel, not in context.** The slide-61 trade: `O(1)` sequential operations makes the stack trainable on GPUs, while `O(n²)` makes *long context* the thing that gets expensive. Adding depth and adding context are not the same purchase.
- **Where it does not transfer:** the argument is about *optimisation of deep compositions*. It says nothing about non-compositional failure modes (bad data, a wrong loss), so "add a skip connection" is not a general repair.

## Cross-links in this wiki

- [[Vanishing & Exploding Gradients]] — the phenomenon the identity path mitigates.
- [[Backpropagation]] / [[Chain Rule for Neural Networks]] — the product-of-Jacobians machinery the `+ I` term survives.
- [[Attention Layer (decoder-only Transformer)]] — where the residual is applied in a transformer block, wrapped around the attention sublayer (and, in practice, around the feed-forward sublayer too); slide 42 puts the `+` after the attention output and before `W_O`.

## Sources

- `raw/sources/2026-12-10 - handwritten-notes - aposd-ch1-transformers-llm-agent-builders.md` — p. 3, step 7 (verbatim quote above) and p. 7 (fragmentary). Page 7 is still flagged in the source note as largely illegible; **the gradient-flow derivation here is standard synthesis, not the learner's transcription.**
- **Enrichment source (2026-12-11):** `Knowledge Wiki/raw/sources/2026-12-11 - cs329z-lectures - intro-to-agentic-systems + llms-for-builders.md` — verbatim transcription of CS 329Z *Engineering AI Agents*, "LLMs for Builders" (`lecture02.pdf`) **slides 42 (Attention Layer — the labelled `Residual Connection` bypass and its `+`), 56–59 (Decoder-only Transformer: embedding → LayerNorm → `Transformer Block × N` → LayerNorm → `LM Head` → `Softmax`), and 61 (Attention vs Recurrence: `O(1)` sequential operations vs `O(n²)` per-layer complexity, table credit *Attention Is All You Need*)**. The PDF is learner-supplied and lives at `state/.tmp/cs329z/lecture02.pdf` (gitignored); the raw note is the committed layer.
- **Not found in either deck:** "Burrell"; any gradient-flow or early-information narrative. Both remain open on this page.
