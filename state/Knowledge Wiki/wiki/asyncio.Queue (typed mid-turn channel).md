<!-- provenance: status=synthesis | source=raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md (undated page assigned 2026-12-08 by continuity; reviewed 2026-12-09) | verified-by=— | date=2026-12-09 -->
# asyncio.Queue (typed mid-turn channel)

**Insight:** `asyncio.Queue[str]` is an **annotation**, `asyncio.Queue()` is an **instance**, and `await queue.get()` **waits instead of failing** — so a steering instruction can be fetched whenever it arrives, without polling and without stalling the application.

## Annotation vs instance

*"`asyncio.Queue[str]` is a type `[annotation]` describing a queue whose items are strings; a typed message you send mid-turn. `[Wait here until a safe moment.]` It describes the expected type while `asyncio.Queue()` creates an instance of that type."*

The distinction is the same trap as `list[str]` vs `list()`: the subscripted form is a *statement about contents*, evaluated by tooling ([[Type Hints Are Not Enforced at Runtime]]), while the call constructs the object. Putting anything other than a `str` in a `Queue[str]` is legal at runtime and wrong by contract.

## `get()` waits

*"`items.append(await steering_queue.get())` — if the queue has nothing to give, instead of immediately failing, get() waits until an item becomes available. get() is an asynchronous operation: it returns an awaitable (specifically a coroutine). Await lets you append the actual instruction instead of the coroutine object itself. await pauses the current routine, not necessarily the whole application; hence while waiting, Python can let other asynchronous tasks run."*

Four things happen in that one line:

1. `get()` is called → returns a **coroutine** ([[Awaitable Chain (call, coroutine, await, result)]]).
2. `await` suspends the *current routine* until an item exists — it does not block the event loop, so other tasks keep running.
3. The await **evaluates to the item** (a `str`), replacing the coroutine.
4. `append` receives the string. Without the `await` it would receive a coroutine object, and every later consumer of `items` would be holding a promise instead of an instruction.

This is why the queue is the *data* half of steering, while the generator's `yield` is the *timing* half: the loop reaches a boundary (yield), and there the harness drains the queue (`get`). See [[Async Generator as a Two-Way Channel]] and [[Loop Verbs (Steer, Allow, Abort)]].

## Failure regime

- **Appending without awaiting.** `items.append(steering_queue.get())` stores a coroutine: it is truthy, it is not the instruction, and any later `str` operation on it fails — often far from the bug.
- **`get_nowait()` in a loop.** Raises `QueueEmpty` immediately; the surrounding `try/except` becomes a busy poll that burns CPU without a `sleep`.
- **One queue shared across sessions.** An instruction left over from a previous turn is delivered to the next one — the failure looks like the agent obeying a stale order, which is nearly impossible to reproduce.
- **An unbounded queue as a control channel.** Thousands of notes queue up while the loop is between boundaries; the loop then applies them in order, long after they were relevant. Steering is a *short note between actions*, not an inbox.
- **A bounded queue that blocks on put.** If the producer is the UI thread, a full queue freezes it; `put_nowait` plus a drop policy is the honest alternative.

## My understanding

> **status=learner-note.** Verbatim notebook lines (the undated page assigned 2026-12-08), flags kept.

- "`asyncio.Queue[str]` is a type `[annotation]` describing a queue whose items are strings; a typed message you send mid-turn. `[Wait here until a safe moment.]` It describes the expected type while `asyncio.Queue()` creates an instance of that type."
- "`items.append(await steering_queue.get())` — if the queue has nothing to give, instead of immediately failing, get() waits until an item becomes available. get() is an asynchronous operation: it returns an awaitable (specifically a coroutine). Await lets you append the actual instruction instead of the coroutine object itself. await pauses the current routine, not necessarily the whole application; hence while waiting, Python can let other asynchronous tasks run."

**Source framing:** the bracketed glosses (`[annotation]`, `[Wait here until a safe moment.]`) are the transcription's insertions into the learner's line and are kept. The failure list is synthesis.

## Sources

- `raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md`, the undated page assigned **2026-12-08** by continuity, reviewed 2026-12-09.
