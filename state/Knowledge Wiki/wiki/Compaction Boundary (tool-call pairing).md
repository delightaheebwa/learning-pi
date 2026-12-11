<!-- provenance: status=synthesis | source=raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md (3 Dec continuation page + 9 Dec page, dated 2026-12-03 and 2026-12-09; reviewed 2026-12-10) | verified-by=— | date=2026-12-10 -->
# Compaction Boundary (tool-call pairing)

**Insight:** compaction cuts a conversation at a **boundary that keeps every tool call together with its result** — not at a fixed position — and it comes in two strengths: *micro* (old tool outputs become placeholders) and *full* (the prefix becomes a condensed summary plus a recent tail).

## The boundary

*"Compaction boundary → the cut point that keeps a tool call together with its result when old messages are summarized. The boundary isn't a fixed position. We first create an initial halfway split, then we apply the compaction logic that must respect the tool-call boundaries."*

Three claims:

- **The unit is the pair, not the message.** A tool call and its result are one semantic object; cutting between them leaves the model a call with no answer (or an answer with no call), and both read as *broken history* rather than as summary.
- **The position is computed, not chosen.** A halfway split is the *initial guess*; the logic then walks to the nearest respected boundary.
- **It is a rule, not a number.** Any code that hard-codes "summarize after N messages" will eventually cut a pair.

## Two strengths

- **Micro-compaction** — *"swaps old tool outputs for short placeholders in memory; only relates to the recent tail."* Cheap, reversible in effect, and it targets the bulk: tool outputs are typically the largest messages in the window and the least useful once read.
- **Full compaction** — *"the other half endorses full compaction (plain summary)"*. Expensive, lossy, and irreversible in the transcript: the old messages are replaced by a condensed account of them.
- **The escalation, added 9 Dec:** *"Around the first threshold we micro compact — bulky tool outputs become short placeholders. Around the second we do a full compaction, building a condensed prefix plus the recent tail, with a boundary that keeps every tool call paired with its result."* So the two strengths are not alternatives; they are **two thresholds** on one curve — reclaim cheap bytes first, and only summarize once placeholders are not enough.

Full compaction's output shape is fixed: a **condensed prefix** plus a **recent tail**, and the boundary between them is the tool-pair-respecting one. The tail is kept verbatim because the current task lives there; the prefix is summarized because it is context, not task.

## Why this is context engineering, not cleanup

Every token spent on history is a token unavailable to the task, so compaction is the pressure valve of the context window (see [[Context Engineering (four components)]]). Doing it badly is worse than not doing it: a summary that splits a call from its result produces a model that re-issues the call or invents the result — a failure that looks exactly like a tool bug.

## Failure regime

- **Cutting inside a pair.** The canonical bug: the summary contains `tool_call(id=7)` and the tail starts with `tool_result(id=7)`; the model cannot join them and either re-runs the call (side effects twice) or hallucinates the result.
- **Compacting the recent tail.** Summarizing the messages the current task is in the middle of destroys the live state — this is why the tail is defined as *kept*, not *compacted*.
- **A fixed index.** Works until message shapes drift (a tool result that arrives as two messages, a retry), then silently splits a pair.
- **Full compaction where micro would do.** Summarizing a conversation to save bytes that placeholders would have saved: the loss is permanent and the saving was available for free.
- **Compaction triggered after degradation.** Both thresholds are about *approaching* the limit; compacting once the window has already overflowed means the request that triggered it fails first.

## My understanding

> **status=learner-note.** Verbatim notebook lines from both date groups, in order (3 Dec, then 9 Dec).

- "Compaction boundary → the cut point that keeps a tool call together with its result when old messages are summarized. The boundary isn't a fixed position. We first create an initial halfway split, then we apply the compaction logic that must respect the tool-call boundaries."
- "Micro-compaction swaps old tool outputs for short placeholders in memory; only relates to the recent tail. The other half endorses full compaction (plain summary)."
- "Around the first threshold we micro compact — bulky tool outputs become short placeholders. Around the second we do a full compaction, building a condensed prefix plus the recent tail, with a boundary that keeps every tool call paired with its result."

**Source framing:** the 3 Dec page states the boundary rule and the two strengths; the 9 Dec page adds the *threshold* ordering. The two are preserved as written — the 9 Dec line does not contradict the earlier one, it supplies the escalation that the earlier page left implicit.

## Sources

- `raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md`, the undated 3 Dec continuation page (compaction block) and the "9th December 2026 — Context Engineering" page. Reviewed 2026-12-10 (the 2026-12-09 group's review date).
