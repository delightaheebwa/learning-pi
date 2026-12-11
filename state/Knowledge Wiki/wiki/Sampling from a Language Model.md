<!-- provenance: status=verified | source=legacy | verified-by=fact-check-agent | date=2026-10-26 -->

# Sampling from a Language Model

## Overview
Generating text from a language model by repeatedly picking the next token according to the model's predicted probability distribution.

## Bigram Sampling
```python
g = torch.Generator().manual_seed(2147483647)
ix = 0  # start with sentinel '.'
while True:
    p = P[ix]           # row = distribution for current char
    ix = torch.multinomial(p, 1, replacement=True, generator=g).item()
    if ix == 0:         # sentinel '.' → end of word
        break
    out.append(itos[ix])
```

## Autoregressive Loop
1. Start with sentinel token
2. Look up probability distribution for current token
3. Sample next token from that distribution
4. Feed sampled token as the next input
5. Repeat until end sentinel is generated

## Key Insight
The same sampling loop works at every scale — bigram, RNN, GPT — just with richer probability distributions. The interface is always: "given context, give me P(next token)."

## Sources

- Karpathy, "The spelled-out intro to language modeling: building makemore" (Neural Networks: Zero to Hero, Lecture 2) — https://www.youtube.com/watch?v=PaCmpygFfXo
- makemore repository: https://github.com/karpathy/makemore

## Decoding strategies (added 2026-12-10)

This loop is the *mechanism*; **how** the next token is chosen from `P(next token)` is a separate decision, and it is the whole content of decoding policy:

- **Greedy** — take the argmax. No exploration, and it loops.
- **Top-k** — keep the `k` most probable tokens, renormalise, sample. Fixes a **count**.
- **Top-p / nucleus** — keep the smallest set whose cumulative probability reaches `p`, renormalise, sample. Fixes a **mass**, so the candidate set adapts to how sharp the distribution is.
- **Beam search** — keep several whole prefixes, scored by summed log-probability; a sequence-level search rather than a per-step truncation.

Full mechanism, contrasts and failure regimes: [[Decoding Strategies (top-k, top-p, beam)]]. The probability those strategies truncate is the product in [[Autoregressive Token-Sequence Probability]].
