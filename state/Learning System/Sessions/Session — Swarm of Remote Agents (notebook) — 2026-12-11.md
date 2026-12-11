# SESSION: Swarm of remote agents — notebook, 11 Dec (standalone paper ingest) — 2026-12-11

> **Purpose:** Capture what happened in this learning session. The assistant uses this to update the Knowledge Base at the end of the session.

## Session Info

- **Date:** 2026-12-11 (the pages themselves are headed *"11th December 2026"*; they were written and ingested the same day)
- **Topic:** two notebook pages on running agents **without a human in front of them** — a swarm of remote agents (no intake screen, no stream parser; prompt in, result out), `asyncio.run()` and the event-loop lifecycle, a webhook as an inbound trigger URL, and the learner's open question about per-agent container/branch isolation when agents run in parallel
- **Mode:** **ingest, standalone (paper)** — no teaching loop, no interrogation, **no graded item**, so **no attempt**, **no mistake**, **no dependency event**, and **no consolidation rung** (nothing was ghost-written into `## My understanding`)
- **Source:** `Knowledge Wiki/raw/sources/2026-12-11 - notebook - swarm-of-remote-agents-and-webhook-2026-12-11.md` — verbatim transcription of **two photographed pages** (WhatsApp batch 2026-12-11 15.08.50), `[?]` flags preserved. Nothing on either page traces to a fetched document; both are the learner's own handwriting.
- **New Concepts Introduced:** 4 (below)
- **Concepts Enriched:** none

---

## What was ingested

| Concept | Type | From |
|---|---|---|
| `Webhook (inbound trigger URL)` | concept | page 1 — *"A URL another service can call to start a job for you."* |
| `Remote Agent Swarm (headless execution)` | design | page 2 — no intake screen, no stream parser, prompt in / result out, *"Hence a swarm can run an agent without us sitting in front of the computer."* |
| `asyncio.run (event loop lifecycle)` | concept | page 2 — coroutine created, event loop started, loop runs the coroutine, waits, returns the result *(if there is one)*, closes the loop |
| `Parallel Remote Agent Isolation (container and branch)` | design | page 2 — the learner's own **Q:**, kept open |

All four are `aiefs`, `developing`, `Last Reviewed` **2026-12-11**, `Next Review` **2026-12-14** (+3d, `concept`/`design` ladder), `Last Q Type` `definitional`, with `Attempts.json` stubs (`attempts: []`, `interval_index` 0, `feynman` null) — **mastery unknown, not zero**.

---

## What the pages actually hold

**The webhook (page 1)** is a one-line definition and nothing else. The definition is the inversion of control: the URL is handed out, another service calls in on an event, and the request starts a job rather than carrying its result. The page's silence is the interesting part — no authentication, no delivery semantics, no return path — and each of those silences is a failure mode: an unauthenticated trigger is a cost hole, an at-least-once sender without a delivery-id dedupe is a duplicate job, and a job with no status surface is one you can start and cannot collect.

**The swarm (page 2)** is a causal claim, marked by the learner's own *"Hence"*: remove the intake screen and the stream parser and the agent can run with nobody present. Both absences bite in places the page does not spell out. Without an intake screen there is no turn in which anyone can be asked anything, so the permission gate must decide by policy and *deny* must be usable ([[Permission Resolver (deferred decision)]]); the loop verbs have nobody to press them ([[Loop Verbs (Steer, Allow, Abort)]]); and the prompt must be self-contained because there is no history behind it. Without a stream parser the only artifact is the final result, so the result has to carry its own evidence — otherwise an unattended run cannot be adjudicated at all. Once no human is attached, the unit of work stops being a prompt and becomes a **queue** of prompts; that is what makes it a swarm, and it is the same geometry as subagent fan-out with the budget moved from bytes to money and time ([[Subagent Fan-out (gather and budget)]]).

**`asyncio.run` (page 2)** is the complete lifecycle, in the learner's own four sentences: `agent.run(...)` creates a coroutine · `asyncio.run(...)` starts an event loop · the loop executes the coroutine · it waits for the coroutine to finish · it returns the result *(if there is one)* · it closes the event loop. The parenthetical is the sharp bit: the return value may be `None`, and a run whose product is its side effects returns nothing at all — the same gap the headless swarm has with its only artifact. `run()` is also the only place the loop is *created*; inside the coroutine you borrow it. That is why `asyncio.run()` cannot be nested in a running loop, and why a per-request `run()` in a service rebuilds every pool the coroutine wanted to reuse ([[Awaitable Chain (call, coroutine, await, result)]]).

**Parallel isolation (page 2)** is the **learner's question**, not a claim, and it is recorded as one. Parallelism converts the workspace and the git working tree from private to contested: two agents in one filesystem race on the same paths, and a single index/working tree means a per-agent *branch* is not by itself isolation — a branch is not a workspace. So the container half and the branch half are one requirement: the branch is meaningless without a checkout to hold it, and the container is what makes the checkout safe. What stays shared afterwards is the merge point, the ordering (isolation removes the serialisation that made a dependency true), and the budget.

---

## Held, not extracted

- **Page 1's first bullet** — *"If reviving `[? likely: rerunning]` some builder + dependency bug (as it depends) across different environment `[environments]`, our agents' care logs `[? likely: core logs]` won't care who is calling it."* Three readings are uncertain in one sentence, and under each of them the sentence asserts something the page does not make checkable. Preserved verbatim in the raw note; no row, no page, no graph record.
- **Page 1's crossed-out pencil line** — excluded as the learner struck it through. Only visible fragments are preserved in the raw note.

---

## Open Questions

- [ ] What does the illegible word after *"its own container which …"* attribute to the container — the code, the environment, or the log?
- [ ] `section` vs `separate` branch: one branch per agent, or a section of a shared branch? The mechanism on the page assumes the former; the notebook does not settle it.
- [ ] Does a headless swarm need a distinct permission *policy artifact* (rather than a per-run decision), given there is no intake screen to ask through?

---

## Gaps & Misconceptions

- [ ] None graded — this was a paper ingest, so nothing was tested and nothing failed. The gaps above are open questions raised by the notes, not diagnosed misconceptions.

---

## Next Steps

- [ ] Nothing is scheduled off this ingest: the four rows are due **2026-12-14** under the +3d `concept`/`design` rung and will surface in the next `/review` that runs in the aiefs scope.
- [ ] Phase 16 "Multi-Agent & Swarms" lessons 08/09 (Role Specialization; Parallel Swarm and Networked Architectures) remain `not-started` — this notebook material is ad-hoc and pre-empts none of them.

---

## Assistant's Summary

Two pages, four concepts, no attempt. The strongest thing on the page is the learner's own causal *"Hence"* — removing the interface is what makes an agent runnable without a person — and the sharpest is the parenthetical *"(if there is one)"*, which names the real cost of headlessness: the return value is all the caller gets. The isolation question is left exactly as asked, with the branch-is-not-a-workspace gap named as the missing piece rather than answered for him.
