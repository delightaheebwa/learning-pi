# Handwritten notes — 10 December 2026 (three subjects, one notebook)

- Provenance: transcribed by the Tutor-side ingest from 8 photographed notebook pages the learner supplied, saved to `Learning System/.tmp/ingest-source-2026-12-10.md` on 2026-12-10. This note is that transcription, copied here verbatim and immutable.
- Subjects, in notebook order: (1) John Ousterhout, *A Philosophy of Software Design*, Chapter 1; (2) a decoder-only Transformer / attention walkthrough (pp. 2–3, plus a rotated fragment on p. 7); (3) an "LLMs for Agent Builders" lecture (Lecture 2) with one page on adversarial/privacy risks of agents (p. 5).
- Legibility: pages **5 and 7** are largely illegible. They are preserved here as fragments only, marked `[illegible]` inline. Adversarial-attack and residual-connection/early-training material is therefore **partial** and flagged for enrichment if the learner supplies the underlying article.
- Light cleanup only, as transcribed: obvious spelling fixed, unambiguous abbreviations expanded. Nothing rephrased or interpreted. `[bracketed italics]` = the transcriber's annotation for uncertain handwriting.

---


## Page 1 — 10th Dec 2026 — Book: A Philosophy of Software Design by John Ousterhout — Chapter 1

- All programming requires a creative mind and the ability to organize your
  thoughts. If you can visualize a system, you can probably implement it in a
  computer program.
- The greatest limitation in writing software is our ability to understand the
  systems we are creating.
- Complexity will still increase over time despite our best efforts, but
  simpler designs allow us to build larger and more powerful systems more
  cheaply before complexity becomes overwhelming.
- In the book, there are two general approaches to fighting complexity:
  1) Eliminate complexity by making code simpler and more obvious
  2) Encapsulate complexity, so that programmers can work on a system without
     being exposed to all of its complexity at once

## Page 2 — Transformers (decoder-only)

- ~~Encoder-decoder~~ Decoder only Transformer (crossed out "Encoder-decoder")
- Need for attention => Attention allows a model to look at other words in a
  sequence and determine which ones are important for processing a particular
  word.
- The Attention Layer
  1) Tokenize + embed (token & positional embedding) => combined representation
     (stacked matrix); each row, one token
  2) Layer Normalization => To keep those embedded numbers contained in the
     embeddings on a more controlled scale, for stability for further
     calculations. So we get normalized token representation.
  3) Query, Key, Value => Here the model multiplies the stacked matrix by the
     W_Q, W_K, and W_V to produce Q, K and V. Query tells the model what a
     token is looking for; Key tells the model what a token can offer or what
     it relates to; Value contains the information that can be passed along to
     other tokens.
- To decode which tokens are relevant, for a certain token, we compare its
  Query against the keys of the other tokens. The model calculates how well
  they match (the Query matches each key producing attention scores).
- Example: token being examined → attention score:
  - The → 0.1
  - cat → 0.8
  - sat → 0.1
- This tells us that when processing "sat", the model gives more attention to
  "cat" than to "The".
- The math notation => QK^T → attention-score matrix
- Note: If you have 4 tokens, you get a 4x4 matrix (each token calculates
  relevance with every other token → 4 times 4)

## Page 3 — Transformers continued (steps 4–7; written as 5)4) / 6)5) / 7)6), page counters before the step numbers)

- 4) Causal attention mask: The model can use the past and present but not the
   future. The masked scores are effectively set to negative infinity before
   softmax, so they receive zero attention.
- 5) Scaling and Softmax: For scaling, divide the attention scores by the
   square root of the key dimension => QK^T / sqrt(d_k). As dimensions get
   larger, the dot products can produce very large numbers which can make
   softmax behave poorly. Scaling helps keep scores at a manageable range.
   - Softmax: Converts the attention scores into weights. Weights add up to 1.
     The model can now use these weights to determine how much information to
     take from each token => Attention weights.
- 6) Multiplying attention weights by Values. Mathematically:
   Attention(Q,K,V) = softmax(QK^T / sqrt(d_k)) V = a new representation
   containing information gathered from relevant tokens.
   - It combines the information from the available tokens according to their
     attention weights. This is the actual information-sharing part of
     attention. Each token now has a representation informed by other tokens
     in the sentence.
- 7) Output projection and residual connection: Our previous new
   representation's dimensions might not match the dimensions expected by the
   rest of the model. To do this we use a learned weight matrix called the
   output projection. It transforms the result back into the model's original
   hidden dimension => Basically reshaping the information into the format the
   next part of the network expects.
   - Residual connection: We add the original input we had before the attention
     calculations to the attention output. It helps information and gradients
     flow through the network.

## Page 4 — 10th December 2026 — LLMs for Agent Builders [Lecture 2]

- LLM Stack: LLM Engineering → LLM Adaptation → LLM Applications
- Probability of a sequence of tokens = Product from the first to last token of
  the probability of the current token given the previous tokens.
- Ex: P(the) = 0.372 → 0.372
      P(claw | The) = 0.001 → 0.001
      P(are | The, claw) = 0.840 → 0.840
      [marginal working numbers partially legible; all the LLM does is produce
       this → Probability of the sequence of text]
- Note: In practice we typically take the sum of the log of probabilities
  instead for numerical stability.
- Discriminative vs Generative Models:
  - Discriminative: learn to distinguish classes → Logistic Regression, SVM
  - Generative: learn the distribution of data → Naive Bayes, Diffusion models
- LLMs are generative, which means we can sample from them.
- When sampling, we don't always have to pick the next likely token. There are
  different sampling (decoding) strategies: e.g. Greedy, Nucleus (top p),
  top k, beam search.
  - top p: sample from top x% ; top k: sample from top n tokens
  - allows us to explore what could come after multiple possible first tokens

## Page 5 — Adversarial agents / risks (header partially legible)

- [Header mostly illegible; something like an article reference about
   adversarial agents / agent attacks]
- Adversarial attacks: e.g. [popups/prompts?] ... manipulate ... loaded to
  agents failing to complete their assigned tasks [~71%?] of the time, due to
  [illegible cause]
- Privacy & security concerns, [malicious? illegible] and typosquatting

[This page is largely illegible; transcribed fragments only. If the learner has
 the source article, the ingest can be enriched later.]

## Page 6 — RAG is a workflow / Tool Use anatomy

- RAG is a workflow!
- Tool Use: Anatomy of a call:
  Select (which tool from schema in route?) → Arguments (typed fields filled
  for the task) → Validate (schema check, confirmed decoding) → Execute
  (sandboxed, result returned to context)
- Key challenges in building agents:
  - Reliability: errors compound in agent setup
  - Training: sparse reward, long horizon, expensive rollouts
  - Long horizon: context grows and drifts
  - Safety: task scope + safe behavior
  - Evaluation: what and how to evaluate
- The Capability-Reliability Gap: While models are becoming more accurate in
  performance, the improvement doesn't automatically translate to increased
  reliability in real world scenarios.
- According to [Princeton?] researchers, there reliability can be defined by 3
  key metrics:
  - Consistency: Will you get the same outcome?
  - Robustness: How do the agents respond to small, irrelevant or slightly
    adversarial perturbations?
  - Predictability: When the agent fails, is the failure due to understandable
    reasons, and is the agent's behavior legible and recoverable?
- Harness audit: Harness Audit Bench shows that while agents may perform well
  at task completion, their performance on harness safety is significantly
  lower.
- Lack of collaboration awareness and overstepping agency

## Page 7 — rotated page, fragmentary continuation (residual connections / deep networks)

- Legible fragments only: "... during training, making deep networks easier to
  train ... has a ... some ... new term approach, but lots ... early to inform
  other already had ..." [Mostly illegible; appears to be a continuation on
  residual connections / training deep networks. Name "Burrell" appears at top.]

## Page 8 — Reflection / multi-agent / memory / ToolFormer / Agents three layers

- [Top margin: "may enable (capabilities) — directed agents (Park et al?
   2025?) — Gorilla (Patton?)" — partially legible]
- Reflection: agents reflect via natural language feedback (Shinn et al.,
  2013 [likely 2023]) Init → trajectory → Evaluation (Internal/External) →
  Reflection → Next trajectory.
- Multi-agent debate to improve reasoning (Du et al 2023) → for a performance
  boost maybe not but better something like speculation [word uncertain]
- Memory: Different types of memory:
  | Type by content  | Definition                  | Example                          |
  |------------------|-----------------------------|----------------------------------|
  | Episodic memory  | Store experience trace (logs) | Generative Agents (Park et al, 2023) |
  | Semantic memory  | Store knowledge/facts/events | (Park et al, 2023)               |
  | Procedural memory| Store skills                | Voyager (Wang et al, '23)        |
- ToolFormer: LLMs can teach themselves to use tools. It trains them to decide
  when APIs to call, when to call them, what args to pass, and how to best
  incorporate the results. Before we would teach the model how and [when] this
  [last clause partially legible].
- Agents: Three Layers. Agent engineering can be divided into:
  1) The system (architecture design etc.)
  2) The data (train examples, demonstration, context)
  3) The evals (+ the metric) — evaluate where [things go wrong]
- When agents aren't doing well or working as expected, a good question to ask
  is: which layer has the problem?
- Workflow vs Compound AI systems:
  - Workflow: code fixes the steps (e.g. [Anthropic?], AlphaCodium 2)
  - Agent: the LLM decides the steps (e.g. ReAct-agent)
- Compound AI systems combine systems which control LLMs with other components
  e.g. MCP, RAG
