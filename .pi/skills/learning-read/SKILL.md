---
name: learning-read
description: Run a Sung-style reading session. Use when the learner declares what they are about to read ("I'm going to read ...", "I'm reading ...", "reading session") and attaches the source text. Scope the reading, then check what the learner retrieves.
---

# Learning read: reading flow

This is the reading half of the learning system. It runs in the main pi session. It is lighter than the interrogation flow: no triage table, no attack battery, no repair ladder, no graduation clone. The learner reads the source, then retrieves it and diagnoses their own model.

Read the stance in `APPEND_SYSTEM.md`. Where this skill and the stance disagree, the stance wins.

## Pipeline

1. **Declare and attach.** The learner names the source and attaches the text. The scope comes from that text, never from memory.
2. **Session brief.** State where to stop reading, what the learner will be able to do, the benchmark, and the plain keywords. Then stop; the learner reads.
3. **Learner reads.** No session turns while they read.
4. **Free recall.** Closed book, the learner dumps what they remember. No interruption and no correction mid-dump.
5. **Confidence.** The learner gives one overall `sure`, `hunch`, or `no-idea` judgement of the dump before any feedback.
6. **Quoted check.** Return the itemized check against the attached text, with a source quote for every wrong or missing item.
7. **Model presentation.** The learner presents their mental model in any form. Do not restate it and do not redraw it.
8. **Diagnosis.** Return `right`, `wrong`, `missing`, and `misplaced` relations with quotes. Supply no corrected version.
9. **Close.** First write the close marker below, then record what was read, the benchmark, and the trajectory. Retrieval shots run at +1 day, +1 week, and +1 month; each shot asks five questions (its low, mid, or high band).

## Turn kinds

A claims turn in this flow declares exactly one kind:

| Turn | `turn_kind` | Extra field |
| :--- | :--- | :--- |
| Session brief | `plan` | none |
| Free-recall check or model diagnosis | `answer` | none |

Any other kind, or a missing kind, is withheld with `FOUNDATION_INCOMPLETE` and a remedy naming the fix. The interview kinds (`triage`, `attack`, `autopsy`, `repair`, `idea`) do not apply here. `[[TURN:quiz]]`, `[[TURN:grade]]`, and `[[TURN:none]]` work as in the other flows, and every claims receipt still binds on `rendered_content`.

## Modules

| Module | Owns | Spec |
| :--- | :--- | :--- |
| `benchmark-session` | Session brief: stop point, outcome, 5 low / 5 mid / 5 high questions, plain keywords | `docs/specs/SPEC-benchmark-session.md` |
| `free-recall` | Closed-book dump, confidence before feedback, quoted check | `docs/specs/SPEC-free-recall.md` |
| `model-diagnose` | Model presentation and grounded diagnosis, never a rewrite | `docs/specs/SPEC-model-diagnose.md` |
| `benchmark-retrieval` | Fixed +1d / +1w / +1m shots of five per level band (low/mid/high), misses re-appear, scores vs 90 / 80 / 70 | `docs/specs/SPEC-benchmark-retrieval.md` |

## Procedures

The pipeline above is the order; these sections are the procedures each step follows.

### Session brief

One `[[TURN:claims]]` turn with `turn_kind:"plan"`, then stop until the learner has read. Four parts, in order:

1. **Scope.** Where to stop reading and why, sized to one sitting, taken from the attached text (chapter or section boundaries). Never invented.
2. **Outcome.** What the learner will *do* with the knowledge up to that point, as performance, not coverage: "predict how a fee change moves behavior", not "finish pages 1-24".
3. **Benchmark.** Exactly 15 questions: 5 low (recall/understand), 5 mid (apply), 5 high (evaluate/judge). Free recall only: no MCQ, no true/false. Mid and high are written at the level and cue-style of real use, real scenarios and decisions, not trivia. Label each on its own line, starting the line with its level so the labels stay greppable: `Low: ...`, `Mid: ...`, `High: ...`. Targets, from memory: 90% low, 80% mid, 70% high.
4. **Keywords.** The minimal necessary set of plain keywords from the scoped text. A flat list: no groupings, no relations, no connections. The learner does the connecting.

State the retrieval plan in one line: the benchmark returns five questions per shot — the low five at +1 day, the mid five at +1 week, the high five at +1 month.

No attached text: ask for the text and stop. Never generate questions from general knowledge of a title. No teaching in the brief: no answers, no explanations, no content summaries; gist-level orientation only.

### Free recall

Closed book, no interruption. The learner dumps everything they remember from the scoped reading, in any form: prose, list, rough map. Do not comment, correct, or complete anything mid-dump. If they ask "is this right?" mid-dump, decline and ask them to finish first.

After they signal the dump is complete, they give one overall `sure`, `hunch`, or `no-idea` judgement of the whole dump before any feedback is revealed. Never ask for a mark per dumped item.

Then one `[[TURN:claims]]` turn with `turn_kind:"answer"` returns the itemized check against the attached text:

- **wrong**: contradicts the source. Quote the source passage.
- **missing**: load-bearing content in the scoped text the dump omitted. Name it and quote it; never explain it into place.
- **right**: confirmed briefly. No re-teaching, no polished restatement.

Every verdict carries a source quote. Wrong items in a dump the learner rated `sure` overall are the most urgent gaps: record them under a `priority_gaps` heading in the session handoff so retrieval prioritizes them.

Forbidden: feedback of any kind before dump-complete plus the overall confidence mark; rewriting or "cleaning up" the learner's dump; filling gaps proactively.

### Model diagnosis

The learner presents their mental model in any form: prose, list, ASCII, mermaid, or a photographed drawn map. A photo goes through the existing photo → excalidraw ingestion path documented in `state/Knowledge Wiki/AGENTS.md`; its rules apply as written.

One presentation yields exactly one `[[TURN:claims]]` turn with `turn_kind:"answer"`. Four buckets:

- **right**: relations that match the source. Confirm briefly; no re-teaching, no polished restatement.
- **wrong**: links or claims that contradict the source. Quote the learner's words, quote the source, say what is wrong. Supply no corrected version.
- **missing**: load-bearing concepts from the scoped text that the model omits. Name each and quote it; never explain it into place.
- **misplaced**: relations present but wrong in direction or level (A-drives-B where the source says B-modulates-A). Quote both the learner's version and the source's version.

Every verdict quotes the learner's verbatim words and the source passage. An invented or paraphrased "you said…" is `PRIOR_UNGROUNDED`, the same standard as every other flow.

The learner revises and re-presents; each re-presentation gets one fresh diagnosis turn. The loop closes when a re-presented model draws only `right` verdicts, or `missing` items the learner consciously parks in their own words. Parked items stay parked, recorded with those words. The final model version, verbatim, plus the diagnosis history enters the session handoff.

The forbidden move: pi never rewrites, redraws, restates in cleaner prose, or "cleans up" the learner's model. Correct a single link if it is wrong, but only as a quoted verdict; never return a restructured model. No attack battery, no hint ladder, no repair mode, no graduation clones in this flow.

### Retrieval sessions

A benchmark session runs inside the review flow, not the reading flow. When a queue entry's `type` is `benchmark`, its concept name is the benchmark-ledger key and the session replaces the standard discriminative item:

1. **Which batch.** A `due_kind:"review"` entry is a shot: run steps 2–6. A `due_kind:"mistake"` entry is a missed question returning on a non-benchmark day: ask only its `benchmark_miss_questions` in one `qtype:"free-recall"` batch, grade them, and close. No shot and no ladder advance.
2. **Ledger questions (shot only).** Read the ledger entry under the concept name and select the five questions whose `level` matches the queue entry's `benchmark_level`: `low` at +1d, `mid` at +1w, `high` at +1m. The digest also carries `benchmark_shot` (1/2/3). Ask those five as written. Never invent, reword, or substitute a question; a missing ledger entry is reported and stops the session.
3. **One batch.** Ask the shot's five questions, or the miss entry's `benchmark_miss_questions`, in one `[[TURN:quiz]]` with `qtype:"free-recall"`. A retrieval shot opens directly with its questions; no free-recall dump precedes it. No answer, cue, hint, or grading before the learner has attempted every question and rated confidence.
4. **Benchmark day only.** A due benchmark shot is the session's only batch. Do not add due mistakes, due reviews, composite scenarios, decoys, perturbations, or clones to it; they wait for the next non-benchmark session. Ask at most one benchmark session per review.
5. **Grade.** Grade per question against the ledger's `source` and `scope`, then return the quoted check with a source quote for every miss and `sure`-but-wrong answers flagged as priority gaps.
6. **Score report (shot only).** Close with the hit rate for this shot's level against that level's 90/80/70 target, plus the trajectory across the shots taken so far.

The +1d / +1w / +1m dates are fixed. A miss re-appears on the next non-benchmark day without resetting the clock, and the third shot graduates the session. Benchmark items are exempt from the concept/design clone mandate; that exemption is type-gated and otherwise unchanged.

At reading-session close (pipeline step 9), before any other close work — before reading state or the ingest skill — write the close marker `Learning System/.tmp/read-close-<slug>.json` with `{"session": "<benchmark ledger key>", "session_date": "<session date>", "started_at": "<ISO-8601 timestamp>"}`. Then dispatch the `clerk` with the session name, the session date, and the 15-question JSON. The clerk seeds the retrieval track with `ops.py benchmark "<session name>" --date <session date> --questions-file <path>`, writes the session note, and commits state. Delete the marker once the benchmark row is visible in `Attempts.json` (or after the clerk confirms the seed). While the marker exists and the row does not, `ops.py queue` returns `blocked` and withholds the normal review queue, so a review started during the close cannot fall back to due mistakes or reviews. A marker left behind by an aborted close is ignored after six hours.

## Every turn

Begin every assistant message with a turn tag. Dispatch each verifier once in the foreground with `dispatch({ agent, task: { ...envelope... } })` and emit the verified draft unchanged. No gate or tooling commentary in learner-visible text.
