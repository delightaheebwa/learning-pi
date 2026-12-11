<!-- provenance: status=synthesis | source=raw/sources/2026-12-10 - handwritten-notes - aposd-ch1-transformers-llm-agent-builders.md (learner's Transformer walkthrough, pp. 2–3 + the p. 7 fragment) | verified-by=— | date=2026-12-10 -->
# Attention Layer (decoder-only Transformer)

**Insight:** attention is the one place in the network where tokens **exchange information**. Everything else in a transformer block is per-token arithmetic — an embedding row, a normalisation, a projection. Attention is the operation that decides, for each token, *which other tokens it reads from and how much of each*: the query is what the token is looking for, the key is what a token advertises, the value is what actually gets handed over, and softmax turns relevance into a distribution over donors.

## Why attention exists at all

The learner's own framing, which is the right level to hold it at:

> "Attention allows a model to look at other words in a sequence and determine which ones are important for processing a particular word."

That is a **context-dependent** operation. A fixed embedding for "bank" cannot distinguish a river from a lender; the vector has to be built by consulting the neighbours. Attention is the mechanism that builds it, and its whole design problem is *how to score relevance in a way that generalises* — which is what Q/K/V is for.

**Decoder-only** is a choice, not an inevitability: the notebook crossed out "encoder-decoder" for this walkthrough. A decoder-only model has no separate encoder stack consuming a source sequence; the same block runs over the tokens generated so far, and the mask (step 4) is what makes that self-conditioning well-defined.

## The walkthrough, seven steps

1. **Tokenize + embed.** Token IDs → token embeddings, plus **positional** embeddings; the two are combined into one stacked matrix, **one row per token**. (The token dimension of the matrix is the sequence length; positional information has to be added because the attention score in step 3 is order-blind.)
2. **Layer normalisation.** Keeps the embedded numbers on "a more controlled scale" for numerical stability downstream. Output: a normalised token representation per row.
3. **Q, K, V projections.** Multiply the stacked matrix by three learned matrices `W_Q`, `W_K`, `W_V`:

   | Tensor | What it answers | Reading |
   |---|---|---|
   | **Q** (query) | "what is this token looking for?" | the request |
   | **K** (key) | "what can this token offer / what does it relate to?" | the advertisement |
   | **V** (value) | "what information gets passed along?" | the payload |

   Note the separation that makes this work: **relevance is scored on K, information is moved from V.** A token can be highly relevant without carrying much, which is exactly why the two are separate projections rather than one.

4. **Score: `QKᵀ`.** Each query is compared against every key; the dot product is the match score. For a sequence of *n* tokens this is an **n × n** matrix — the learner's concrete case is 4 tokens ⇒ "each token calculates relevance with every other token → 4 times 4". Row *i* is how much token *i* attends to each token *j*.
5. **Causal mask.** A decoder may use the past and the present, never the future: masked entries are "effectively set to negative infinity before softmax, so they receive zero attention". The mask is applied **before** the softmax because `exp(−∞) = 0` — masking after the softmax would leave the remaining weights un-normalised.
6. **Scale, then softmax.** Scores are divided by `√d_k`: "as dimensions get larger, the dot products can produce very large numbers which can make softmax behave poorly", so scaling keeps the score range manageable. Softmax then converts scores into **weights that sum to 1** — a per-row distribution over donors. This is the same softmax as [[Softmax Function]] with the same failure mode (large logits ⇒ saturated distribution ⇒ vanishing gradient), which is the actual reason for the `1/√d_k` factor.
7. **Multiply by V, project, add the residual.** `Attention(Q,K,V) = softmax(QKᵀ/√d_k)·V` — a new representation per token that combines the values of the tokens it attended to, weighted. Then:
   - **Output projection:** a learned `W_O` maps the result back to the model's hidden dimension, "basically reshaping the information into the format the next part of the network expects" (it also mixes the per-head results when there are multiple heads).
   - **Residual connection:** add the input that entered the block to the attention output; the notes' reason is that it "helps information and gradients flow through the network". See [[Residual Connection (gradient flow)]].

## The one thing that is easy to get backwards

The scores come from **Q against K**, and the weights that come out multiply **V**. The dot product decides *who*; V decides *what*. Everything else (mask, scale, softmax, projection) is bookkeeping around that single sentence. The common verbal slip — "attention weights the keys" — breaks the mechanism, because keys are consumed by the score, never by the mix.

## Boundary note on the notes (annotation, not a correction of the source)

The p. 2 ordering places layer norm **after** embedding and before the Q/K/V projections. That is the mechanism (normalise before you compute scores so the products stay in range) but not the whole wiring of a modern decoder: pre-LN blocks normalise the input to *each* sublayer and again after the final block, and the normalisation seen at step 2 is the first of those. Worth flagging because the ordering is a real design choice, not an implementation detail — post-LN transformers are famously harder to train, which is the same "gradients do not flow" story as the residual.

## Failure regimes

- **Fixed context, no attention needed:** if the relevant information is already in the token's own embedding (a lookup-style task), attention adds cost and depth without benefit.
- **Long sequences:** the score matrix is n × n, so cost grows quadratically. "Attention lets the model look at everything" is paid for in memory and compute, which is why windowed/sparse variants exist.
- **Order-blind without position:** strip the positional embedding and the mechanism becomes a bag-of-tokens mixer — the mask still permits any prefix, but "who came first" is gone.

## From the learner's notes (verbatim, 2026-12-10)

> - "Need for attention => Attention allows a model to look at other words in a sequence and determine which ones are important for processing a particular word."
> - "4) Causal attention mask: The model can use the past and present but not the future. The masked scores are effectively set to negative infinity before softmax, so they receive zero attention."
> - "5) Scaling and Softmax: For scaling, divide the attention scores by the square root of the key dimension => QK^T / sqrt(d_k). As dimensions get larger, the dot products can produce very large numbers which can make softmax behave poorly. Scaling helps keep scores at a manageable range."
> - "6) Multiplying attention weights by Values. Mathematically: Attention(Q,K,V) = softmax(QK^T / sqrt(d_k)) V = a new representation containing information gathered from relevant tokens."

## Sources

- The learner's handwritten Transformer walkthrough, 2026-12-10, pp. 2–3 — `raw/sources/2026-12-10 - handwritten-notes - aposd-ch1-transformers-llm-agent-builders.md`. No external text was fetched for this ingest; the step list is the learner's, the mechanism commentary above is synthesis.
- Related: [[Softmax Function]], [[Softmax Subtract-Max Trick]] (the same `exp/normalise` underflow problem), [[Residual Connection (gradient flow)]], [[Token]], [[Text Tokenization]], [[Word Embeddings (nn.Embedding)]].
