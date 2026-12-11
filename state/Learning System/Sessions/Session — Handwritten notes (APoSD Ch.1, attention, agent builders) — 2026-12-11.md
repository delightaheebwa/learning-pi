# SESSION: Handwritten notes — Ousterhout *APoSD* Ch.1 · decoder-only attention · *LLMs for Agent Builders* Lecture 2 — 2026-12-11

> **Purpose:** Capture what happened in this learning session. The assistant uses this to update the Knowledge Base at the end of the session.

## Session Info

- **Date:** [[2026-12-11]] (notes themselves dated **2026-12-10**; ingested as of 2026-12-10, reviewed the next day 2026-12-11 at the learner's request)
- **Topic:** three subjects in one notebook — (1) John Ousterhout, *A Philosophy of Software Design*, **Chapter 1**; (2) a **decoder-only Transformer** attention walkthrough; (3) **LLMs for Agent Builders, Lecture 2** (LLM stack → agents), including one page on adversarial/privacy risk
- **Mode:** standalone ingest — **no Tutor interrogation, no lesson file, no `Pending Ingest.json`, no Scout digest**. A read/ingest, not a teaching loop.
- **Prerequisites Reviewed:** none — nothing was retrieved, graded, or repaired
- **New Concepts Introduced:** `Complexity as the Design Limit (Ousterhout)` · `Attention Layer (decoder-only Transformer)` · `Residual Connection (gradient flow)` · `Autoregressive Token-Sequence Probability` · `Generative vs Discriminative Models` · `Decoding Strategies (top-k, top-p, beam)` · `Tool Use — Anatomy of a Call` (`procedure`) · `RAG as a Workflow` · `Capability-Reliability Gap` · `Agent Memory Types` · `Agent Three Layers (system, data, evals)` · `Workflow vs Agent vs Compound AI System` · `Reflection & Multi-Agent Debate`

---

## What We Covered

The source is a verbatim transcription of eight photographed notebook pages, preserved as `Knowledge Wiki/raw/sources/2026-12-10 - handwritten-notes - aposd-ch1-transformers-llm-agent-builders.md` (raw layer, immutable). Three strands:

### 1. *A Philosophy of Software Design* — Chapter 1 (p. 1)

- **The bottleneck is comprehension, not the machine:** *"The greatest limitation in writing software is our ability to understand the systems we are creating."* Implementation follows from visualisation, so the scarce resource is the model in a human head.
- **Complexity grows anyway.** Simpler designs do not stop it; they buy **runway** — more system per unit of accumulated incomprehensibility.
- **Two approaches, and they are not on one scale:** (1) make code simpler and more obvious (reduces the total); (2) **encapsulate** complexity so a programmer works on part of the system without seeing all of it (redistributes it behind an interface).
- Cross-linked to [[Waterbed Theory]], which reaches the same "you cannot eliminate it" conclusion but asks *where* complexity lands rather than *which resource* it spends.

### 2. Decoder-only Transformer — the attention layer (pp. 2–3, fragment on p. 7)

- Why attention: it lets the model weigh *other tokens* when processing a given token.
- The walkthrough, seven steps: **tokenize + embed** (token + positional, one row per token) → **layer norm** → **Q/K/V projections** (query = what it seeks, key = what it offers, value = the information passed) → **`QKᵀ` scores** (4 tokens ⇒ a 4×4 matrix) → **causal mask** (−∞ before softmax ⇒ exactly zero attention to the future) → **scale by `1/√d_k` then softmax** (weights sum to 1; scaling because large `d_k` makes dot products large and softmax behaves badly) → **× V** (`softmax(QKᵀ/√d_k)·V`) → **output projection + residual**.
- The one-step discriminator recorded on the page: **relevance is scored on the keys; the information that moves comes from the values.**
- Residual connection: add the pre-attention input to the attention output — *"helps information and gradients flow through the network"*.
- ⚠️ **Page 7 is largely illegible** (rotated continuation on residual connections / training deep networks; the name "Burrell" appears). Only fragments are preserved, and the early-information reading on the wiki page is **labelled inference, not transcription**.

### 3. *LLMs for Agent Builders* — Lecture 2 (pp. 4, 6, 8; page 5 fragmentary)

- **LLM stack:** engineering → adaptation → applications.
- **Sequence probability:** `P(t₁…tₙ) = ∏ P(tᵢ | predecessors)`; the worked example (0.372 × 0.001 × 0.840) shows one unlikely token sinking the joint; **sum the logs** for numerical stability.
- **Generative vs discriminative:** distinguish classes (logistic regression, SVM) vs learn the data distribution (naive Bayes, diffusion); LLMs are generative, hence samplable.
- **Decoding:** greedy / top-p (mass) / top-k (count) / beam search; the motive is exploring what can follow several possible first tokens.
- **Agent reliability:** the **capability-reliability gap**; three metrics — **consistency**, **robustness**, **predictability**; **Harness Audit Bench** scoring task completion high and harness safety low; "lack of collaboration awareness and overstepping agency".
- **RAG is a workflow**; **tool use anatomy** = select → arguments → validate → execute (sandboxed, result to context); **ToolFormer** teaches itself all four decisions.
- **Memory types:** episodic (traces; Generative Agents), semantic (facts), procedural (skills; Voyager).
- **Agents, three layers:** system / data / evals, with the diagnostic *"which layer has the problem?"*
- **Workflow vs agent vs compound AI system:** code fixes the steps / the LLM decides the steps / a system built from several components (MCP, RAG).
- **Reflection & multi-agent debate:** `Init → trajectory → eval (internal/external) → reflection → next trajectory`; debate (Du et al. 2023) with the learner's own hedge kept — *"for a performance boost maybe not but better something like speculation"*.

### ⚠️ Legibility note (load-bearing for this ingest)

**Pages 5 and 7 are largely illegible.** Page 5 (adversarial attacks / privacy / typosquatting) exists only as fragments — a task-failure figure around **71%** with no unit and no legible cause clause — and page 7 (residual connections / training deep networks) is a rotated fragment. Consequences, recorded deliberately:

- The adversarial material is ingested as `Agent Attack Surface (fragmentary, 2026-12-10)` with provenance **`status=unverified`**; it states what *cannot* be claimed, refuses to propagate the 71%, and lists the enrichment questions. It carries **no** Active Concepts row and **no** graph propositions.
- The residual-connection page is complete on the mechanism (standard gradient-flow synthesis) but marks its p. 7 "early information" story as **inference from fragments**.
- **Flagged for enrichment:** if the learner supplies the underlying article (or re-photographs pages 5 and 7), both pages should be revised and the fragment banner removed — not before.

---

## Concepts Status After Session

| Concept | Previous Status | New Status | Mastery Type | Notes |
|---------|----------------|------------|--------------|-------|
| Complexity as the Design Limit (Ousterhout) | — (new) | developing | pending / **unknown** — no attempt recorded | next review 2026-12-14 (+3d) |
| Attention Layer (decoder-only Transformer) | — (new) | developing | pending / unknown | next review 2026-12-14 |
| Residual Connection (gradient flow) | — (new) | developing | pending / unknown | next review 2026-12-14; p. 7 fragment flagged |
| Autoregressive Token-Sequence Probability | — (new) | developing | pending / unknown | next review 2026-12-14 |
| Generative vs Discriminative Models | — (new) | developing | pending / unknown | next review 2026-12-14 |
| Decoding Strategies (top-k, top-p, beam) | — (new) | developing | pending / unknown | next review 2026-12-14 |
| Tool Use — Anatomy of a Call | — (new) | developing | pending / unknown | `procedure`; next review 2026-12-14 |
| RAG as a Workflow | — (new) | developing | pending / unknown | next review 2026-12-14 |
| Capability-Reliability Gap | — (new) | developing | pending / unknown | next review 2026-12-14 |
| Agent Memory Types | — (new) | developing | pending / unknown | next review 2026-12-14 |
| Agent Three Layers (system, data, evals) | — (new) | developing | pending / unknown | next review 2026-12-14 |
| Workflow vs Agent vs Compound AI System | — (new) | developing | pending / unknown | next review 2026-12-14 |
| Reflection & Multi-Agent Debate | — (new) | developing | pending / unknown | next review 2026-12-14 |

**5 → 18 concept/procedure rows + 2 benchmark rows** on the aiefs side. Every new row has an `Attempts.json` stub with `attempts: []` and `interval_index 0`, so **mastery is unknown, not zero** — the scheduler dates are stubs and nothing here has been retrieved once.

---

## Demonstrations of Understanding

None. This was an ingest of learner-supplied material, not an interrogation: no closed-item batch, no micro-check, no Feynman explain-back, no `grade-audit`. Nothing here should be read as evidence that any of the thirteen concepts is held.

**Learner-authored understanding (P1.7):** no consolidation rung ran, so the ingest received **no `learner_understanding` / `learner_model` handoff**. The wiki pages therefore carry **no** `## My understanding` block written on the learner's behalf — instead, each page quotes the learner's own handwritten lines **verbatim** under `## From the learner's notes (verbatim, 2026-12-10)`, with the AI's commentary kept outside the quotes. Nothing is attributed to the learner that they did not write.

---

## Open Questions

- [ ] **Page 5 / page 7 enrichment** — the adversarial and residual pages need the source article (or a re-read of the photograph) before their claims can be stated properly. The 71% figure stays unclaimed until then.
- [ ] **Multi-head attention** — the notes describe one attention layer; heads, and how the output projection mixes them, are not covered anywhere in the notebook.
- [ ] **The escalation rule** — what evidence justifies moving a stage from code-decided (workflow) to model-decided (agent)? The lecture names the axis; it does not give the test.
- [ ] **Which layer owns a consistency failure** — the three-metric readout from the reliability lecture and the three-layer split are not obviously one-to-one.
- [ ] **`[Princeton?]` and the Harness Audit Bench name** — unverified transcription; needs the lecture's own citation before it is quoted onward.

---

## Gaps & Misconceptions (recorded as source caveats, not learner errors)

- [ ] The semantic-memory row's "knowledge/facts/**events**" overlaps the episodic row's "trace"; the wiki page states the clean cut (*true independent of any run* vs *what this run did*) as an annotation, not a correction of the source.
- [ ] The p. 2 ordering places layer norm after embedding and before Q/K/V; modern pre-LN decoders normalise the input to each sublayer — annotated on the attention page rather than silently reordered.
- [ ] "confirmed decoding" in the tool-use anatomy is almost certainly **constrained** decoding; flagged as a transcription reading.
- [ ] Citation dates carry the learner's own uncertainty: Shinn et al. "2013 [likely 2023]", and the debate note's "speculation [word uncertain]". Preserved as written.

---

## Next Steps

- [ ] Retrieval touches these thirteen rows from **2026-12-14**; none has been retrieved once, so the first `/review` encounter is the first evidence for any of them.
- [ ] Enrich `Agent Attack Surface (fragmentary, 2026-12-10)` and the p. 7 half of `Residual Connection (gradient flow)` when the source article or a better photograph is available.
- [ ] **Position unchanged:** the Phase 1 L10 curriculum pointer (Checkpoint 6/6, mini 1/3 — Kernel PCA) and the Structured Outputs branch resume (A+1n nested-object depth) are both untouched by this ingest.

---

## Assistant's Summary

Thirteen concepts ingested from three subjects the learner read on 10 Dec 2026 — Ousterhout's complexity-as-comprehension-limit, the decoder-only attention walkthrough end to end, and the agents lecture's spine (sequence probability → decoding → RAG/tool use → reliability → memory → three layers → workflow vs agent). Fourteen wiki pages were written and three existing pages enriched; the two illegible pages are preserved as fragments and flagged rather than filled in with plausible content. No teaching, no grading, no attempts, no mistakes, no dependency events, and **no position pointer moved**: this is a durable record, not progress through the curriculum.
