# Review — Psychology of Money (Introduction) — benchmark — 2026-12-01

- **Track/Source:** aiefs — Morgan Housel, *The Psychology of Money*, Introduction: The Greatest Show on Earth (learner-supplied PDF; 15-question ChatGPT benchmark, share id 6b05d698-a7bc-83e9-b17b-c6affa3f92f9). Scope stops before Chapter 1.
- **Type:** benchmark · **Q type:** `free-recall` × 5 (the shot batch) → **Last Q Type `free-recall`**
- **Why this slot:** the digest's only queue entry — `due_kind: review`, `benchmark_shot: 1`, `benchmark_level: low`, `benchmark_questions: 5`. Shot 1 was due 2026-11-25 and was taken late, on 2026-12-01, because the ledger's `shots` was still `[]` (no shot had ever been recorded). A benchmark day is the session's only batch, so the two overdue Psychology concept rows (2026-11-27) and the L10 resume pointer waited.
- **Questions:** the five **low-band** ledger questions, asked as written from `Core/🎯 Benchmarks.json`. Nothing was reworded, substituted, or invented.
- **Targets retrieved:** **none supplied** — the envelope carried no `targets[]` on any item, so no graph ids were recorded on the attempt.

## Questions and answers

| # | Question (ledger, verbatim, idx from the ledger) | Learner answer (verbatim) | Verdict |
|---|---|---|---|
| 1 | What is the book's central argument about the relationship between money and psychology? | "People's behaviour with money can be explained better through the lens of psychology." | **PASS** |
| 2 | According to Housel, what is the key difference between how physics and finance work? | "Physics is bound by strict rules that are always followed. In the finance world, it is more nuanced and can't be explained with just numbers." | **PASS** |
| 3 | Why does Housel believe knowing what to do financially is not enough? | "He believes you need to have good behaviour with money to be financially successful." | **PASS** |
| 4 | Which two fields does Housel argue help us understand financial behavior better than finance alone? | "Psychology, History" | **PASS** |
| 5 | What are the three human qualities Housel mentions when explaining why people bury themselves in debt? | "Greed; Anxiety; Desire to appear to have a good impression in front of others." | **FAIL** |

## Verdicts

- **Shot 1 (low band): 4/5 = 80% against the 90% target → MISS.** Every verdict is the grade-audit receipt's, unaltered: items 1–4 **pass** (`miss_class: null`), item 5 **fail** (`miss_class: cue`). Confidence is **`null` on every item** (the Part A dump and the confidence marks never arrived — logged as-is, not re-run), `hints: 0`, `pow: none` (a benchmark shot carries no repair battery), `feynman: none` (benchmark rows are exempt from the concept/design clone mandate).
- **Why 1–4 pass:** each retrieves the Introduction's own claim, not a paraphrase of the book's title. (1) names the psychology lens on behaviour; (2) contrasts law-bound physics with behaviour-driven finance ("Physics isn't controversial. It's guided by laws. Finance is different. It's guided by people's behaviors."); (3) gets the soft-skill claim (how you behave is more important than what you know); (4) names both lenses, psychology and history, "not finance".
- **Why 5 fails:** the source line is *"To grasp why people bury themselves in debt you don't need to study interest rates; you need to study the history of greed, insecurity, and optimism."* Greed is there. "Anxiety" is a fair neighbour of **insecurity**. The third slot was filled with **impression-management** ("desire to appear to have a good impression in front of others") — a real Housel idea, but a *later* one (the man-in-the-car paradox), confusable precisely because both ideas explain overspending. The wrong proposition was selected for the cue, not a wrong label for the right one → `miss_class: cue`.

## Recorded state

- **Attempts.json — one attempt for the whole shot** (never five), dated 2026-12-01: `fail`, `type: benchmark`, `q_type: free-recall`, `level: low`, `hints: 0`; no `confidence` (null), no `targets`, no `mode` (normal session). Net: `interval_index` 0 → **1**, `consecutive_correct` 0, `consecutive_wrong` 0 → 1, `last_reviewed` 2026-11-24 → **2026-12-01**, `next_review` 2026-11-25 → **2026-12-08** (shot 2, mid band). Mastery **0.00** advisory (one attempt, one miss).
- **Benchmark ledger** (`Core/🎯 Benchmarks.json`): shot 1 appended to the session's `shots` — `{"date": "2026-12-01", "shot": 1, "level": "low", "results": [...]}`, five entries with `idx` aligned to ledger questions 1–5, each `level: low`, `result: pass|fail`, `confidence: null`.
- **Mistakes ledger:** **one new row**, dated 2026-12-01, for the Q5 miss — error type `structural`, self-attribution prefixed `[miss: cue] `, status `active`, retries 0, next retry **2026-12-02**. Its Question cell carries the ledger question verbatim, so `ops.py queue` can rebuild `benchmark_miss_questions` for the short re-ask.
- **Active Concepts:** row synced — `last_reviewed` 2026-11-24 → **2026-12-01**, `next_review` 2026-11-25 → **2026-12-08**, `Last Q Type` `—` → **`free-recall`**, status stays `developing` (shot 1 of 3 recorded; the third recorded shot graduates the row).
- **Advisory mastery:** **0.00** — Feynman `—` (exempt; no explain-back was elicited on a benchmark shot).

## Persistence note — the transcript's "no shot, no attempt" instruction was not applied (surfaced)

The transcript asked for "**NO new shot recorded** (shots stays `[]`), **NO Attempts.json attempt**, ladder dates unchanged". That is the **miss re-ask** rule, not the shot rule, and applying it here would have broken the benchmark ladder, so the canonical shot semantics were applied instead:

- `Learning System/AGENTS.md`: "a fixed `1/7/30`-day ladder, result-agnostic, with one attempt per retrieval shot, so `interval_index` always gains 1 (never -1 or +2)" … "Each shot asks the five ledger questions of its level band". The "records no new shot or `Attempts.json` attempt and never moves the dates" clause belongs to the *miss* sentence immediately before it — the `due_kind:"mistake"` re-ask — not to a shot that was actually asked.
- `.pi/skills/learning-system/SKILL.md`: "Benchmark uses 1, 7, and 30 days, fixed regardless of result — each retrieval shot records one attempt and advances the ladder one step."
- `.pi/skills/learning-read/SKILL.md` (Retrieval sessions): a `due_kind:"review"` entry **is** a shot (steps 2–7), the score report is a *shot-only* step, "the third shot graduates the session", and only a `due_kind:"mistake"` entry skips the ladder advance.
- Operational consequence, checked: had `next_review` stayed at 2026-11-25, `ops.py queue` would surface shot 1 (low band) as the session's only batch on **every** future review, so the mid/high bands and the third-shot graduation could never fire; and with `shots` empty there would be no `results` for `_benchmark_miss_questions` to read, so the Q5 re-ask could not be built at all.

What the transcript got right and was applied: the verdicts (4 pass / 1 fail, `miss_class: cue`), the 80% vs 90% MISS, and the Q5 miss returning as a short re-ask on the next non-benchmark session. What was **not** stored: a hand-written `benchmark_miss_questions` array on the ledger entry — `ops.py queue` derives it at queue time from the shot's `results` plus the open Mistakes row, so a stored copy would be a second source of truth. The derived mechanism is the Mistakes row above.

## Carry-forward

The Q5 cue — *greed, insecurity, optimism* — as a three-slot free recall on a fresh surface, plus one discriminator against the man-in-the-car idea (optimism about the future vs status-signalling to neighbours). The other four low-band answers are banked; shot 2 (mid band) is due 2026-12-08.
