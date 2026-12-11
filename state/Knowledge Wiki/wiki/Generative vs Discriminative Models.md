<!-- provenance: status=synthesis | source=raw/sources/2026-12-10 - handwritten-notes - aposd-ch1-transformers-llm-agent-builders.md ("LLMs for Agent Builders", Lecture 2, p. 4) | verified-by=— | date=2026-12-10 -->
# Generative vs Discriminative Models

**Insight:** a **discriminative** model learns the boundary between classes — it models `P(y | x)` and throws away everything about how the inputs themselves are distributed. A **generative** model learns the distribution of the data — `P(x)`, or `P(x, y)` — so it can *produce* inputs, not only label them. The distinction matters here because an LLM is on the generative side, and that is the entire reason sampling is possible.

## The split, as the lecture draws it

The learner's two lines:

| | What it learns | Examples in the notes |
|---|---|---|
| **Discriminative** | "learn to distinguish classes" → `P(y \\| x)` | Logistic Regression, SVM |
| **Generative** | "learn the distribution of data" → `P(x)` / `P(x, y)` | Naive Bayes, Diffusion models |

- The examples are chosen to make a second point: the split is **not** old-vs-new, and not simple-vs-deep. Naive Bayes is a classical generative model; diffusion models are a modern deep one; logistic regression and an SVM sit on the other side despite being very different classifiers.
- The nearest-neighbour pair worth holding: [[Naive Bayes]] vs logistic regression — same task, opposite commitments. Naive Bayes models the class-conditional feature distributions (and assumes they factor), then inverts with [[Bayes rule]]; logistic regression models the decision boundary directly and never represents `P(x)`. Naive Bayes' independence assumption can be badly wrong and it still classifies well; logistic regression is usually the better classifier *because* it does not spend capacity modelling what it does not need.
- **The consequence the lecture pulls out:** "LLMs are generative, which means we can sample from them." A classifier gives you a label per input; a generator gives you **inputs**. Every agent capability below in this notebook — decoding strategies, tool calls, workflows — is downstream of that one property.

## Why the distinction is load-bearing rather than taxonomic

- **It predicts what interface you get.** Generative ⇒ a distribution you can draw from, score, and condition. Discriminative ⇒ a score for a fixed output space. If your system needs "propose the next thing", you need the generative side; [[Autoregressive Token-Sequence Probability]] is what supplies it.
- **It predicts the failure modes.** A discriminator's errors are mislabels near the boundary (calibration, class imbalance). A generator's errors are **invention**: it can emit anything in its support, including strings that are legal and false — the failure that makes schema checks insufficient in [[Structured Outputs (JSON contract)]].
- **It explains why the same weights serve both roles.** A generative model can answer a classification question by comparing `P(x | y)·P(y)` across classes (that is [[Naive Bayes]] with a stronger model). The reverse is not available: a pure discriminator cannot hand you a plausible input.
- **It is a statement about the *target of the fit*, not about the architecture.** The same neural network trained on a classification loss is discriminative; trained on a next-token loss it is generative.

## Failure regime

- **"Generative = better" is the misreading.** For a fixed, well-specified labelling task with plenty of labels, a discriminative model is usually the more accurate and cheaper choice — it spends nothing on modelling `P(x)`, which is irrelevant when `x` is given.
- **Generation is not automatically calibrated.** Sampling from `P(x)` inherits the model's distortions; a generative model can be confidently wrong in a way a discriminator cannot express. See [[Capability-Reliability Gap]].
- **Hybrid cases blur the line** — energy-based and sequence-to-sequence models, or a generative model used as a reranker. The useful question in those cases is which distribution is actually being fit, not which label the architecture wears.

## From the learner's notes (verbatim, 2026-12-10)

> - "Discriminative vs Generative Models:
>   - Discriminative: learn to distinguish classes → Logistic Regression, SVM
>   - Generative: learn the distribution of data → Naive Bayes, Diffusion models"
> - "LLMs are generative, which means we can sample from them."

## Sources

- `raw/sources/2026-12-10 - handwritten-notes - aposd-ch1-transformers-llm-agent-builders.md`, p. 4. Related: [[Naive Bayes]], [[Bayes rule]], [[Likelihood]], [[Logits & Log-odds]], [[Sampling from a Language Model]].
