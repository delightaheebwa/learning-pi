<!-- provenance: status=synthesis | source=raw/sources/2026-12-11 - notebook - swarm-of-remote-agents-and-webhook-2026-12-11.md (page 2, dated 11th December 2026) | verified-by=— | date=2026-12-11 -->
# asyncio.run (event loop lifecycle)

**Insight:** `asyncio.run()` is the seam between ordinary synchronous Python and the asynchronous world — it takes a coroutine object, starts a **fresh event loop**, lets the loop run that coroutine to completion, hands back the return value, and closes the loop. It is the one place where the loop is *created* rather than merely used.

## The claim, as written

*"asyncio.run() enables us to run kernel `[? possibly: normal]` Python code to execute asynchronous function agent.run(). In asyncio.run(agent.run(...)) creates a coroutine, `[agent.run()]` starts an event loop `[?]`. The event loop executes the coroutine. It waits for the coroutine to finish. It returns the result (if there is one) and closes the event loop."*

Two flags are carried, not resolved. `kernel` vs `normal` is a transcription uncertainty on the same word — the sentence's meaning survives either way: plain synchronous code is the *caller*, and the async function is what gets run. The `[?]` after "starts an event loop" marks the bracketed `[agent.run()]` insertion, i.e. the page's own note that what gets created first is the **coroutine**, and the loop is what runs it.

## The lifecycle, in order

The learner's four sentences are the whole mechanism:

1. **`agent.run(...)` creates a coroutine.** Calling an `async def` does not execute the body — it builds the object that will ([[Awaitable Chain (call, coroutine, await, result)]]). Nothing has run yet at this point.
2. **`asyncio.run(...)` starts an event loop.** The loop is the executor: a scheduler that owns the thread and decides which runnable coroutine advances next.
3. **The loop drives the coroutine to completion.** Every `await` inside the agent returns control to the loop; the loop resumes the coroutine when the awaited thing is ready. This is why *"await pauses the current routine, not necessarily the whole application"* — the loop is what keeps other work moving.
4. **The value comes back and the loop closes.** `run()` returns the coroutine's return value, then shuts the loop down (and finalises async generators and the default executor with it).

The load-bearing consequence is that the loop is **created here and destroyed here**. Inside the coroutine you only ever borrow the running loop; you never own it.

## "The result (if there is one)"

The parenthetical is the learner's, and it is the honest part of a run call: an agent's final answer is just the coroutine's return value, and that value may well be `None` — a run whose product is its side effects (files written, a commit made) returns nothing, and there is no implicit transcript. Anything the caller needs beyond the return value has to be returned or persisted deliberately, which is the same problem a headless run has with its only artifact ([[Remote Agent Swarm (headless execution)]]).

## Failure regime

- **Nesting the loop.** `asyncio.run()` inside an already-running loop raises (`RuntimeError`): one thread runs one loop, so the fix is to `await` on the loop already running, never to start a second one.
- **Passing the function, not the call.** `asyncio.run(agent.run)` hands over a plain function; the coroutine is never created, so nothing runs.
- **Creating the coroutine and dropping it.** `coro = agent.run(...)` with no `run(coro)` — Python warns "coroutine was never awaited" on some paths only; the body never executes.
- **Expecting a handle.** `run()` returns the *value*, not a task: there is nothing to cancel afterwards. Cancellation has to happen inside, at a boundary ([[Loop Verbs (Steer, Allow, Abort)]]).
- **Expecting the loop to outlive the call.** Objects bound to the closed loop — a queue made before the call, a client whose connection pool was built inside it — are unusable afterwards ([[asyncio.Queue (typed mid-turn channel)]]).
- **Blocking inside the coroutine.** One loop, one thread: a synchronous call inside a coroutine stalls every other task on that loop, and correct use of `run()` cannot hide it.
- **One `run()` per request in a long-lived service.** Each call builds and tears down its own loop and its own pools, so the entry-point usage that is right for a script is wrong for a server.

## Nearest neighbours

- **`await`** — suspends *this* routine on an *existing* loop. `asyncio.run` *creates* the loop that `await` will suspend on. The awaitable chain page describes a chain that only works once a loop exists; this is where the loop comes from.
- **A task** — the loop's own handle on a coroutine it is running concurrently with others. `run()` is the synchronous, one-shot, single-entry-point version.
- **`loop.run_until_complete(...)`** — the older manual form: you create the loop, then run it. `asyncio.run()` bundles create, run, close.

## My understanding

> **status=learner-note.** Verbatim notebook lines (page 2, headed "11th December 2026"), `[?]` flags preserved.

- "asyncio.run() enables us to run kernel `[? possibly: normal]` Python code to execute asynchronous function agent.run(). In asyncio.run(agent.run(...)) creates a coroutine, `[agent.run()]` starts an event loop `[?]`. The event loop executes the coroutine. It waits for the coroutine to finish. It returns the result (if there is one) and closes the event loop."

**Source framing:** the notebook's sequence is complete and correct as a description of the lifecycle. The failure regimes, the "one loop per thread" rule, and the script-vs-server distinction are synthesis added here and labelled as such.

## Sources

- `raw/sources/2026-12-11 - notebook - swarm-of-remote-agents-and-webhook-2026-12-11.md`, page 2 (`asyncio.run` / event loop), dated 11th December 2026.
