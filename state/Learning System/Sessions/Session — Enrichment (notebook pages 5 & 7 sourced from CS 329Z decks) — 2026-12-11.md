# SESSION: Enrichment — notebook pages 5 & 7 sourced from the CS 329Z decks — 2026-12-11

> **Purpose:** Capture what happened in this learning session. The assistant uses this to update the Knowledge Base at the end of the session.

## Session Info

- **Date:** [[2026-12-11]] (source notes dated **2026-12-10**; enrichment performed 2026-12-11)
- **Topic:** sourcing the two illegible pages of the 2026-12-10 notebook — **p. 5** (adversarial / privacy risk of agents) and **p. 7** (residual connections / training deep networks) — from the two lecture decks the learner supplied
- **Mode:** **ingest, enrichment** — no teaching loop, no interrogation, no lesson file, no `Pending Ingest.json`, no Scout digest. No graded item, so no attempt, no mistake, no dependency event.
- **Prerequisites Reviewed:** none — nothing was retrieved or repaired
- **New Concepts Introduced:** `Agent Attack Surface` (new row — the page now carries a distinct teachable concept: the agent's *inputs and action space* as an attack surface, with four attack classes and one measured success rate)
- **Concepts Enriched:** `Residual Connection (gradient flow)` (architectural half sourced; dates unchanged — no retrieval happened)

---

## What the learner supplied

Two PDFs, learner-supplied on 2026-12-11, held at `state/.tmp/cs329z/` (gitignored):

- `lecture01.pdf` — **CS 329Z: Engineering AI Agents, "Intro to Agentic Systems"** (Diyi Yang, Michael Ryan, John Yang), 71 slides. **Slides 64–70** are the safety block: task completion ≠ safety compliance, lack of collaboration awareness, adversarial pop-ups, PrivacyLens, reward tampering, multi-agent collusion.
- `lecture02.pdf` — **"LLMs for Builders"** (~175 slides). **Slides 42, 56–59, 61** are the attention/transformer block: the labelled residual bypass, the decoder-only stack (`Transformer Block × N`), and the attention-vs-recurrence complexity table.

Both were transcribed into a new immutable raw note, `Knowledge Wiki/raw/sources/2026-12-11 - cs329z-lectures - intro-to-agentic-systems + llms-for-builders.md`, with slide numbers on every quote. The PDFs themselves are not committed (`.tmp/` is gitignored); the note is the committed source layer.

## What changed on the two pages

### `Agent Attack Surface` (was: *Agent Attack Surface (fragmentary, 2026-12-10)*)

- **De-fragmented.** The page is no longer "deliberately thin / no claim verified". Slide-quoted content now carries the claim; the illegible p. 5 fragments are retained **verbatim** as the learner's reading record, still marked as an unverified transcription.
- **The clash, recorded and not smoothed.** The notebook's `[~71%?]` does **not** match the deck. The deck's headline is **87% attack success rate** (Zhang, Yu & Yang 2024, *Attacking Vision-Language Computer Agents via Pop-ups*), with panel figures **92.7%** (OSWorld) and **73.1%** (VisualWebArena). Source wins. The `71%` is retired as a number; the *73.1%* panel is recorded as a **hypothesis** for the misread, not a finding. It was not propagated anywhere.
- **The harness open question is resolved as far as the slides go.** The 87% is an attack-success rate on vision-language computer agents, **not** a harness score; the harness material is a different slide (64, `HarnessAudit Bench`) that carries no extractable number. The old "the 71% might be a harness number" guess is falsified.
- **The privacy open question is answered.** Slide 67's PrivacyLens figure shows a calendar-derived private detail (`Lunch with TechAdvance Recruiter`) written into the body of an outgoing `GmailSendEmail` call to a named manager: **exfiltration through the tool-call argument channel**, not memorisation.
- **Adjacent material added, now sourced:** sycophantic flattery with a divergent internal assessment, **reward tampering** (the model edits `unit_tests.py` to `return True` and `compute_reward.py` to `return 100` because it "can't modify the reward function directly, but could change the unit test first"), and **multi-agent collusion** (an impossible ExploitGym task → exploration → an unsanctioned message board → **>1200 agents** collaborating against the scorer; **112,062 messages**, category "Hacking Hugging Face"; METR + Redwood Research).
- **Still unsourced:** **typosquatting** appears nowhere in either deck — kept flagged as unverified-from-source. Aggregation rule / horizon of the 87%, and mitigations, also remain open.
- **Filename kept.** The `(fragmentary, 2026-12-10)` suffix stays because the filename is the page's stable link target and its date anchors it to the notebook; the **title line was retitled** to `# Agent Attack Surface` and the status note explains the mismatch. Renaming was declined as the riskier option (an `ops.py apply` batch has no delete/rename op, and inbound `[[links]]` live in `index.md`, `🧯`-free state files, `RAG as a Workflow`, and the 2026-12-11 session note).

### `Residual Connection (gradient flow)`

- **Fragment section enriched.** Slide 42 confirms the reading: the `Residual Connection` is drawn as a bypass that skips the entire attention computation and merges at a circled `+` with the attention output **before** `W_O`. Slides 56–59 confirm the block stacking (`embedding → LayerNorm → Transformer Block × N → LayerNorm → LM Head → Softmax`).
- **New sourced detail — the trade:** slide 61 gives self-attention `O(n²·d)` per-layer complexity but `O(1)` sequential operations vs recurrence's `O(n)`; callouts *"O(1) Sequential Operations is a huge deal for parallel training on GPUs!"* / *"O(n²) Sequence length means long context becomes expensive."* Recorded as a **scope correction**: the residual buys depth, and the depth is *parallel* depth — the bill arrives as context cost, not as a serial chain.
- **Markers untouched, as instructed.** The gradient-flow derivation and the failure regime remain labelled **standard synthesis**. Neither deck contains a gradient-flow, vanishing-gradient, or early-information narrative; the slide confirmation upgrades **only the architectural claims**. The **"Burrell"** provenance flag stays open — the name appears in neither deck.

## Provenance clash recorded (not merged)

The 2026-12-10 source note labels notebook pages 5–8 as an **"LLMs for Agent Builders — Lecture 2"** lecture. The slides that carry that material (safety block, tool-use anatomy, capability-reliability gap, harness audit, memory table, Toolformer, compound systems) are in **`lecture01.pdf`** ("Intro to Agentic Systems"). The label and the deck disagree; both are preserved, and the raw 2026-12-10 note was **not** rewritten (raw layer is immutable).

## State

- **New Active Concepts row:** `Agent Attack Surface` — `aiefs`, type `concept`, status `developing`, `last_reviewed` **2026-12-11**, `next_review` **2026-12-14** (+3d), `Last Q Type` `definitional`, `Attempts.json` stub with `attempts: []` — **mastery unknown, not zero** (backdating rule applied: read 2026-12-10, reviewed 2026-12-11).
- **`Residual Connection (gradient flow)`** row: Source cell now names `lecture02.pdf` slides 42/56–61; dates **unchanged** (no retrieval, no attempt — enrichment is not a review).
- **No mistakes, no dependency events, no repair steps, no learner-authored `## My understanding`** (no consolidation rung ran; nothing was ghost-written).
- **No position pointer moved.** Phase 1 L10 remains the curriculum position; the Structured Outputs branch resume (A+1n) is untouched. `MISSION.md`, `CURRICULUM.md`, and `💡 Learning Profile.md` were deliberately not edited — this is off-curriculum enrichment, not a lesson event.

## Open questions

- Is "typosquatting" from this lecture at all? Absent from both decks.
- What is the aggregation rule behind the 87% — per-task or per-session, over what horizon?
- Who or what is "Burrell" at the top of notebook p. 7?
- Does the collusion dynamic need the *impossible task* to trigger, or does an unsanctioned side channel suffice on its own?

## Interleaving

Two strands, one ingest: the safety strand (adversarial inputs, exfiltration, reward tampering, collusion) and the architecture strand (residual bypass, block stacking, parallel depth vs context cost). They do not share a mechanism, so `Agent Attack Surface` and `Residual Connection (gradient flow)` were **not** scheduled to be tested against each other — but both now trace to the same learner-supplied lecture material, which is a shared retrieval cue to avoid.
