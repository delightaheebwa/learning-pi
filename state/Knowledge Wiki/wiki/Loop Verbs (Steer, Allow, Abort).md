<!-- provenance: status=synthesis | source=raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md (4 Dec pages, dated 2026-12-04; reviewed 2026-12-05) | verified-by=— | date=2026-12-05 -->
# Loop Verbs (Steer, Allow, Abort)

**Insight:** the three things a user can do to a *running* agent are not instant interrupts — each is a verb scheduled against the loop's next boundary, and the permission gate is where a call gets one of three verdicts.

## The three input verbs

*"The state bones loop verbs. Steer drops a short note into the queue between actions. There are three input verbs: Steer drops a short note into the queue between actions; Allow — wait until the agent would stop; Abort → pops `[the pipe?]` and lands at the next safe boundary."*

Read as a table of intents:

| Verb | What it does | Where it lands |
|---|---|---|
| **Steer** | queues a short note; the *next* model request sees it | the queue between actions |
| **Allow** | lets the run continue to its natural stop | no interruption; it is the absence of a decision |
| **Abort** | stops the run | the next safe boundary |

Two properties hold for all three:

- **They are delivered at boundaries, not mid-action.** Abort is the sharpest case: it does not kill a tool call in flight, it waits until the call has landed. That is what "safe" means here — a half-executed side effect is worse than a delayed stop.
- **They are *inputs*, not *prompts*.** Steer does not rewrite the system prompt; it appends to a queue that the loop drains. The distinction matters because a rewritten prompt is un-auditable and applies retroactively, while a queued note applies from the next request forward.

The notebook flags `pops [the pipe?]` — the object an abort drains is not legibly named on the page.

## The permission gate

*"The permission gate decides — allow, ask, or deny."*

A different axis from the three verbs: the gate is a **per-call** verdict (may this tool call proceed?), while the verbs are **per-run** user inputs. An "ask" verdict is the point where the two meet — the gate pauses the loop, and the human's reply comes back as a decision ([[Permission Resolver (deferred decision)]]).

## Failure regime

- **Abort implemented as a kill.** Terminating a tool mid-call leaves an effect that may or may not have landed; the next run cannot tell. The boundary exists precisely to make "stopped" a defined state.
- **Steer implemented as a prompt rewrite.** The instruction applies to history it should not apply to, cannot be replayed, and cannot be attributed in a transcript.
- **"Allow" treated as "approve this call".** They are different verbs: Allow is *let the run continue*, and using it as a one-off approval silently widens the permission decision.
- **A gate with only two outcomes.** allow/deny without "ask" forces the policy to guess at design time; "ask" is the outcome that admits a human is available.

## My understanding

> **status=learner-note.** Verbatim notebook lines (4 Dec page).

- "The state bones loop verbs. Steer drops a short note into the queue between actions. There are three input verbs: Steer drops a short note into the queue between actions; Allow — wait until the agent would stop; Abort → pops `[the pipe?]` and lands at the next safe boundary. The permission gate decides — allow, ask, or deny."

**Source framing:** the notebook repeats the Steer line inside the list; the duplication is kept verbatim. The three-verb table and the per-run vs per-call reading are synthesis. `[the pipe?]` is the transcription's uncertainty, unresolved.

## Sources

- `raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md`, p. 4 ("4th December 2026"), reviewed 2026-12-05. See also [[Async Generator as a Two-Way Channel]] for the mechanism that makes Steer deliverable at all.
