<!-- provenance: status=synthesis | source=raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md (4 Dec page + its continuation, dated 2026-12-04; reviewed 2026-12-05) | verified-by=— | date=2026-12-05 -->
# Async Generator as a Two-Way Channel

**Insight:** an async generator is not a list you pull from — it **hands out a value at a `yield` and can receive a value sent back at that same point**, and that two-way suspension is the mechanism that lets a steering note reach a loop that is paused mid-run.

## The definition, as noted

*"Async generator → A function that hands out values one at a time and can also receive values sent back to it."*

The two directions:

- **Out:** `yield x` publishes `x` to the consumer, one value per step. That is why a harness can step the loop (`async for node in run`, [[The 20-Line Agent Core]]) instead of receiving a finished result.
- **In:** the expression *evaluates to* whatever the consumer sends back. `steer = yield Boundary.MODEL_REQUEST` `[?]` is the notebook's sketch of exactly this: publish "we are at a model-request boundary", and receive the instruction that arrives while the loop waits there.

## Why this is the steering mechanism

*"yield hands out a value at a boundary and receives whatever is sent back in; that is how steering reaches a paused loop. Ending the generator abruptly leaves no place to send a `[value back?]`."*

- A paused generator is a **live frame**: it has not returned, so its local state (the run, the queue, the boundary it stopped at) still exists.
- The consumer's `send()` resumes it *at the yield*, which means the value arrives inside the loop's own control flow — not as a message appended to history by someone outside.
- The last sentence is the failure mode stated by the notes themselves: **close or exhaust the generator and the channel is gone.** An instruction that arrives after the last yield has nowhere to land, which is why a run must not end while a steer is in flight.

Contrast with a plain coroutine: it can be awaited once and returns one value. Repeated handouts plus repeated injections require `yield` — see [[Awaitable Chain (call, coroutine, await, result)]] for the one-shot case.

## Failure regime

- **Collecting without sending.** `[n async for n in run]` drains every step and never injects: the loop is steppable but not steerable, and the steering queue fills with instructions nobody reads.
- **Sending after close.** The abrupt end the notebook names — the instruction is delivered to a finished generator and vanishes (or raises), usually at exactly the moment a user tried to abort.
- **Yield points placed for convenience.** The consumer can only inject where the generator chooses to pause. A yield in the wrong place makes steering either too late (after the request) or unsafe (mid-tool).
- **Treating it as a queue.** The generator holds state; a queue holds data. Replacing one with the other loses the "paused frame" that made injection meaningful ([[asyncio.Queue (typed mid-turn channel)]] is the data side, and the two are usually used together).

## My understanding

> **status=learner-note.** Verbatim notebook lines (4 Dec page and its continuation).

- "Async generator → A function that hands out values one at a time and can also receive values sent back to it."
- "yield hands out a value at a boundary and receives whatever is sent back in; that is how steering reaches a paused loop. Ending the generator abruptly leaves no place to send a `[value back?]`."
- "Only a coroutine expression can both give out and take in. Steer = yield Boundary.MODEL_REQUEST `[?]`"

**Source framing:** the `Steer = yield …` line is flagged `[?]` in the transcription — it is a sketch, not a finished statement. The "live frame" explanation is synthesis of standard generator semantics, labelled as such.

## Sources

- `raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md`, p. 4 and its continuation page ("awaitable mechanics"), reviewed 2026-12-05.
