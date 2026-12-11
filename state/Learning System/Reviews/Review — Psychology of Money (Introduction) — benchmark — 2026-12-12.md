# Review — Psychology of Money (Introduction) — benchmark — 2026-12-12

- **Track/Source:** aiefs — Morgan Housel, *The Psychology of Money*, Introduction: The Greatest Show on Earth (learner-supplied PDF; 15-question ChatGPT benchmark, share id 6b05d698-a7bc-83e9-b17b-c6affa3f92f9). Scope stops before Chapter 1.
- **Type:** benchmark · **Q type:** `free-recall` × 5 (the shot batch) + one `free-recall` mistake re-ask → **Last Q Type `free-recall`**
- **Why this slot:** the digest's only queue entry — `due_kind: review`, `benchmark_shot: 2`, `benchmark_level: mid`, `benchmark_questions: 5`. Shot 2/3, the **mid band at +1 week**, due 2026-12-08 and taken **2026-12-12**. A benchmark day is the session's only batch, so the `Psychology of Money (Chapter 1)` shot 2 (also due 2026-12-12) was deferred to the next benchmark day — one benchmark slot per review. The second item in this note is the open Q5 mistake re-ask (Mistakes row dated 2026-12-01), asked at the learner's request: *"i guess we could do those deferred items now"*.
- **Questions:** the five **mid-band** ledger questions, idx 6–10, asked as written from `Core/🎯 Benchmarks.json`. Nothing was reworded, substituted, or invented.
- **Targets retrieved:** **none supplied** — the envelope carried `targets: []` on both items, so no graph ids were recorded on the attempt.
- **Mode:** normal (AI present). `--mode solo` does not apply.

## Questions and answers

| # | Question (ledger, verbatim, idx from the ledger) | Learner answer (verbatim) | Verdict |
|---|---|---|---|
| 6 | Why does Housel compare financial behavior to human behavior rather than the predictable laws of physics? | "because financial behavior is more something that is influenced by human emotions" | **PASS** |
| 7 | Why might two people have equally convincing but completely different explanations of the same financial event? | "because of their different mental models of the world built by their different experices" | **PASS** |
| 8 | How does the example of investors selling during a bear market demonstrate the importance of psychology? | "the emotion of fear was a key factor to their selling" | **PASS** |
| 9 | Why does Housel think studying interest rates alone cannot fully explain why people get into debt? | "because the reason they do is largely explained by their experiences adn the current info they have at the time." | **PASS** |
| 10 | What does Housel mean when he suggests that financial knowledge tells us what to do, but not what happens in our heads when we try to do it? | "it tells us the right way but it doesnt tell us how we should behave to follow that right way" | **PASS** |

## Verdicts

- **Shot 2 (mid band): 5/5 = 100% against the 80% target → PASS.** Every verdict is the grade-audit receipt's, unaltered: items 6–10 all **pass**, `miss_class: null` on every item. Confidence **`sure` on all five** (the learner's mark, verbatim: "sure for all"), `hints: 0`, `pow: none` (a benchmark shot carries no repair battery), `feynman: none` (benchmark rows are exempt from the concept/design clone mandate). No `sure`-but-wrong pairing exists — five `sure` marks, five passes — so **no false-confidence flag**.
- **Why each passes:**
  - **Q6** names the emotional driver — financial behaviour is governed by human emotion rather than law-like prediction, matching the Introduction's "physics is guided by laws, finance is guided by people's behaviors" contrast.
  - **Q7** names both halves of the divergence: a **mental model of the world** built by **different experiences** — the claim that equally convincing, incompatible explanations are a difference of priors, not of intelligence.
  - **Q8** spells out the psychology term in the bear-market example: selling into a crash is driven by **fear**, not by the arithmetic of returns.
  - **Q9** refuses the rate-arithmetic frame and puts the cause in **experience plus the information the moment supplies** — the Introduction's point that interest rates are not the load-bearing variable in debt.
  - **Q10** draws the knowledge/behaviour line itself: financial knowledge "tells us the right way" but not "how we should behave to follow that right way" — the soft-skill claim that *how you behave is more important than what you know*.

## Mistake re-ask (Introduction Q5, retrieval-clean)

- **Question asked (verbatim):** "What are the three human qualities Housel mentions when explaining why people bury themselves in debt?"
- **Learner answer (verbatim):** "greed, fear, insecurity" → **FAIL** (`miss_class: discrimination`, 0 hints, no confidence supplied).
- **Why it fails:** greed and insecurity are correct — the source line is *"you need to study the history of greed, insecurity, and optimism."* The third slot was filled with **fear**, which is not one of the three; **optimism** owns it (people borrow because they expect things to keep getting better). So the confusable **rotated** from impression-management (shot 1, 2026-12-01) to fear (this re-ask) — the third slot keeps drawing a neighbouring Housel emotion rather than the target word. This was a **retrieval-clean** re-ask: the answer was never revealed, so the miss measures retrieval.
- **Scope note:** a `due_kind: mistake` re-ask records **no** `ops.py attempt` and **no** ledger shot, and never moves the 1/7/30 ladder dates. It closes through the **existing** Mistakes row dated 2026-12-01 (retries 0 → 1, next retry 2026-12-02 → **2026-12-13**, self-attribution extended) — no duplicate row was appended.

## Recorded state

- **`Attempts.json` — one attempt for the whole shot** (never five), dated 2026-12-12: `Psychology of Money (Introduction) — benchmark` **pass** (`type: benchmark`, `q_type: free-recall`, `level: mid`, `confidence: sure`, `hints: 0`; no `targets`, no `mode`). Net: `interval_index` 1 → **2**, `consecutive_correct` 0 → **1**, `consecutive_wrong` 1 → 0, `last_reviewed` 2026-12-01 → **2026-12-12**, `next_review` 2026-12-08 → **2027-01-11** (shot 3, high band). Mastery **0.62** advisory. The re-ask recorded no attempt.
- **Benchmark ledger** (`Core/🎯 Benchmarks.json`): shot 2 appended to the session's `shots` — `{"date": "2026-12-12", "shot": 2, "level": "mid", "results": [...]}`, five entries with `idx` aligned to ledger questions 6–10, each `level: mid`, `result: pass`, `confidence: sure`. The 15-question bank, the seed `date` (2026-11-24) and the scope string are unchanged; shot 1 was not touched.
- **Mistakes ledger:** **no new row** — the 2026-12-01 row updated in place (status stays `active`, retries 0 → 1, next retry **2026-12-13**, self-attribution extended with today's outcome).
- **Active Concepts:** row synced — `last_reviewed` 2026-12-01 → **2026-12-12**, `next_review` 2026-12-08 → **2027-01-11**, `Last Q Type` stays **`free-recall`**, status stays `developing` (the third recorded shot graduates the row); the Open-Question cell gains the shot-2 score report.
- **Advisory mastery:** **0.62** — Feynman `—` (exempt; no explain-back is elicited on a benchmark shot).

## Score report

| Shot | Band | Due | Taken | Result | Target | Verdict |
|---|---|---|---|---|---|---|
| 1 | low (+1d) | 2026-11-25 | 2026-12-01 | 4/5 = 80% | 90% | MISS |
| 2 | mid (+1w) | 2026-12-08 | 2026-12-12 | **5/5 = 100%** | 80% | **PASS** |
| 3 | high (+1m) | 2027-01-11 | — | — | 70% | not yet asked |

**Trajectory: 80% (shot 1) → 100% (shot 2).** The mid band cleared its target with room; shot 3 (high band) is the last rung and the third recorded shot graduates the row.

## Carry-forward

The Q5 thread (greed / insecurity / optimism) stays open as an `active` Mistakes row and returns as a short re-ask on the next non-benchmark session — the third slot needs a discriminator against **fear** (anxiety about the future) and **optimism** (expecting things to keep getting better), since the same slot has now drawn two different neighbours. Shot 3 (high band) is due **2027-01-11**.
