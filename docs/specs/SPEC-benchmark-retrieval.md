# Spec: `benchmark-retrieval` — the 1-day / 1-week / 1-month shots

Module of: `docs/specs/CAPABILITY-MAP-reading-mode.md` (approved 2026-11-24;
amended 2026-12-01 — see below)

## Objective

The benchmark questions generated in `benchmark-session` come back as spaced
retrieval at **+1 day, +1 week, +1 month** — fixed three shots, never reset
(user decision 2026-11-24). Each shot asks **five questions**, one level band:
the low five at +1 day, the mid five at +1 week, the high five at +1 month. A
retrieval session opens directly with that shot's five questions from memory
(no free-recall dump), scores them against the **90% low / 80% mid / 70% high**
targets, and records the trajectory. Sung's spacing rule of thumb is exactly
this ladder, and his caveat governs the design: "the interval matters far less
than what you do in the session" (#88, #101).

User story: "The day after my reading session, review nudges me. I answer my
five low benchmark questions cold, rate my confidence, then get the graded
check with quotes and my ranking against the low target. At one week the five
mid questions; at one month the five high. If I miss one, it comes back next
session — the clock doesn't restart."

Amendment 2026-12-01: the free-recall dump is post-reading only. Retrieval
shots do not open with it; confidence is still rated on every question before
feedback.

## Behavior

1. **Persistence.** At reading-session close, the 15 benchmark questions are
   ingested as retrieval items with level labels (`low|mid|high`), the
   scoped-source reference, and due dates at session date +1d, +1w, +1m. The
   first shot's five low questions are due at +1d, the mid five at +1w, the
   high five at +1m. A due benchmark session enters the existing review queue
   machinery (`ops.py queue`) as the session's **only** batch: due mistakes and
   concept reviews wait for the next non-benchmark session. The close writes
   `.tmp/read-close-<slug>.json` before the ingest starts and removes it once
   the benchmark row exists; while it is present, `ops.py queue` returns
   `blocked` and withholds the normal queue, so a review started during the
   close cannot fall back to due reviews.
2. **Fixed schedule.** Each of the 15 questions is asked at its one shot
   regardless of outcomes. A miss marks the question to re-appear as a short
   re-ask on the learner's next **non-benchmark** session, never as a sixth
   question on a benchmark day, but **never resets, shortens, or extends the
   1d/1w/1m ladder**. The re-ask is not a shot: it writes no new ledger shot and
   no `Attempts.json` attempt. After the +1m shot the session graduates out of
   the queue. (The existing interval ladders in `ops.py`
   —`memory [0,1,3,7,14,30,60]` etc. — remain untouched for concept/memory
   items; benchmark items are a separate track.)
3. **Session shape.** Each due retrieval session:
   a. that shot's five benchmark questions answered from memory, one
      generate-before-feedback batch — no answers shown until the learner has
      attempted every question and rated confidence;
   b. graded check: per-question pass/fail with source quotes; `sure`-wrong
      flagged as priority gaps;
   c. running score report: hit rate for this shot's level vs its target after
      this shot, plus trajectory across shots so far.

   A **miss re-ask** on a later non-benchmark day is shorter: the queued
   `benchmark_miss_questions` from the matched ledger shot, answered and graded
   in one batch. No score report and no ladder advance.
4. **Recording.** Per-question, per-shot results and per-level hit rates are
   written through the existing review-close machinery (`review-clerk` →
   `ops.py apply` → `Attempts.json`/concept tables or a benchmark ledger —
   decided in the plan phase), committed at review close like all state
   writes, and auditable.

Hard rules:

- Free-response questions (the `free-recall` qtype) only; recognition/MCQ is
  contract-banned already.
- The 1d/1w/1m dates are fixed; nothing the learner does moves them.
- Each shot is exactly five questions from its level band; the batch is never
  expanded with the remaining ten.
- A benchmark day asks only the benchmark batch; due mistakes and reviews wait
  for the next non-benchmark session.
- A missed benchmark question returns as a short re-ask on a non-benchmark day,
  never as a sixth question on a benchmark day, and never advances the ladder.
- A benchmark batch is exempt from the normal review batch's
  perturbation/misapplication/decoy and 3-line-trace composition; the ledger
  questions are asked as written.
- Benchmark items never alter the scheduling of concept/memory/procedure
  items and vice versa.
- Feedback always quotes the source; scores are recorded, not just displayed.

## Commands

- Verify: `scripts/learn-check --no-load`; state tools: `python3 state/scripts/ops_test.py`

## Project Structure

- `state/scripts/ops.py` — benchmark track: fixed `[1, 7, 30]` schedule,
  queue inclusion, graduation after the third shot
- `state/Learning System/` — persistence of benchmark items + scores
- `.pi/skills/learning-review/SKILL.md` (or `learning-read` — plan decision)
  — retrieval-session shape
- Gate/review invariants + tagged tests

## Testing Strategy

- `ops_test.py`: benchmark items queue at +1/+7/+30; a miss re-queues for
  the next session without touching the ladder; third shot graduates the
  item; concept/memory scheduling unaffected. An in-flight read-close marker
  blocks the normal queue; a stale marker or a seeded benchmark row does not.
- Gate test: answers or feedback revealed before the learner attempts all
  questions + confidence are withheld.
- Gate test: a score report that doesn't match the recorded attempts is
  withheld.
- Contract: `R-*` invariants bind fixed-schedule, generate-before-feedback,
  and score recording to these tests.

## Boundaries

- Always: three fixed shots of five level-band questions; misses re-appear
  without resetting; scores recorded per level per shot.
- Ask first: changing [1,7,30]; changing the five-per-shot cap; adaptive
  resets; asking questions outside due dates.
- Never: let benchmark results alter concept/memory/procedure scheduling;
  reveal answers before generation; delete the score history at graduation.

## Success Criteria

1. A reading session's 15 questions appear due in three five-question level
   bands at +1d (low), +1w (mid), +1m (high), each as the session's only batch.
2. Misses re-appear as a short re-ask on the next non-benchmark session; the
   ladder dates never move and the re-ask records no shot or attempt.
3. Each session runs that shot's five questions → graded check → score
   report, with feedback withheld until every question is attempted and
   confidence is rated.
4. Per-level hit rates vs 90/80/70 are recorded across all three shots and
   visible in the trajectory report.
5. `ops_test.py` and `learn-check --no-load` pass with the new track.

## Open Questions

- Exact persistence shape (extend `Attempts.json` + Active Concepts vs. a
  dedicated benchmark ledger) — plan phase.
- Whether the existing review-session-audit/review-gate close machinery
  covers benchmark sessions as-is or needs a scoped extension — plan phase.
