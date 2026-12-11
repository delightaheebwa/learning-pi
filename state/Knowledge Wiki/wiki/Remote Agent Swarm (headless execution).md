<!-- provenance: status=synthesis | source=raw/sources/2026-12-11 - notebook - swarm-of-remote-agents-and-webhook-2026-12-11.md (page 2, dated 11th December 2026) | verified-by=— | date=2026-12-11 -->
# Remote Agent Swarm (headless execution)

**Insight:** a "swarm of remote agents" is the same agent loop with the **interface removed** — no intake screen and no stream parser — so the whole contract shrinks to *prompt in, result out*, which is what lets the run happen with nobody sitting in front of it.

## The claim, as written

*"Swarm of remote agents. Here we have no intake `[? possibly: interactive]` screen and no stream parser. We can just give it a prompt, let it execute a task, and receive the result. Hence a swarm can run an agent without us sitting in front of the computer."*

The word the transcription flags is `intake` vs `interactive` — the page may be saying *no interactive screen*. Either reading names the same absence, and both readings are kept rather than merged into one. ("**Hence**" is the learner's: the second sentence is drawn from the first, not a separate observation.)

## What each absence removes

**No intake screen.** The intake screen is the surface that turns an agent run into a conversation: it is where a human types a follow-up, and — more structurally — where the harness can ask for approval. Remove it and there is nobody to answer, so every decision must already be decidable by policy:

- the permission gate must return a verdict without a human ([[Permission Resolver (deferred decision)]]), and *deny* must be a usable answer rather than a stall;
- the three loop verbs have nobody to press them ([[Loop Verbs (Steer, Allow, Abort)]]) — so a headless run is uninterruptible by construction, and the only bounds that survive are the ones set before it started;
- the prompt has to be **self-contained**: there is no session history to lean on, so the input carries its own context ([[Context Engineering (four components)]]).

**No stream parser.** The stream is a display surface: a parser turns tokens or events into something a UI renders while a user watches. Remove it and the only artifact left is the final result — which means the result has to carry its **own evidence**: what ran, what failed, what was skipped. Without that, an unattended run is unadjudicable, because the thing that would have told you it went wrong never existed.

## Why that yields a swarm

Once no human is in the loop, one prompt is no longer the right unit — a **queue** of prompts is. Interactivity is replaced by throughput: submit n independent tasks, collect n results, and the interesting engineering moves from the interface to the bookkeeping (run ids, retries, budgets, and where results land). A webhook is one way the queue gets fed from outside ([[Webhook (inbound trigger URL)]]).

This is the same fan-out geometry as [[Subagent Fan-out (gather and budget)]] with one difference that matters: a fan-out's children return into **one parent's context**, so their reports must fit a shared budget. Remote runs return to **whoever holds the queue** — nothing shares a context window, so the budget is money and time instead of bytes, and the isolation question becomes the real one ([[Parallel Remote Agent Isolation (container and branch)]]).

## Nearest neighbours

- **The interactive CLI agent** — the same loop, with a human attached: the intake screen and the stream parser are exactly what the remote swarm drops.
- **A job-queue worker** — prompt in, result out, retries and acks; the agent is the payload, the queue is the harness.
- **A scheduled batch job** — same headlessness, but the trigger is the clock rather than a submitted prompt.

## Failure regime

- **A run that waits for a human.** An approval path with no auto-policy blocks forever, and the queue backs up behind it.
- **A silent denial.** Policy denies, nothing is logged, and the operator reads a missing result as a slow one.
- **An un-evidenced result.** "Done" with no diff, no exit code, no tool list — there is no stream to fall back on for the check.
- **A prompt that assumes a session.** "Fix it" with no referent; a headless run has nothing earlier to point at.
- **No run id or status surface.** Results cannot be attributed, retried, or audited — the swarm becomes a log-less fan-out of side effects.
- **Unbounded submission.** Headlessness scales the mistake as easily as the work: no concurrency cap, no per-run timeout, no total budget.
- **A retry that duplicates the side effect.** With no human watching, only an idempotency key stands between a transient failure and the same commit or payment twice ([[Single Flight (in-flight dedupe)]] for the in-process case).

## My understanding

> **status=learner-note.** Verbatim notebook lines (page 2, headed "11th December 2026"), `[?]` flags preserved.

- "Swarm of remote agents. Here we have no intake `[? possibly: interactive]` screen and no stream parser. We can just give it a prompt, let it execute a task, and receive the result. Hence a swarm can run an agent without us sitting in front of the computer."

**Source framing:** the notebook gives the observation and its consequence. The mechanisms (which decisions lose their human, what the result must therefore carry, what the unit of work becomes) are synthesis on this page, marked as such — the learner did not write them, and this page does not present them as his.

## Sources

- `raw/sources/2026-12-11 - notebook - swarm-of-remote-agents-and-webhook-2026-12-11.md`, page 2 (swarm of remote agents), dated 11th December 2026.
