<!-- provenance: status=synthesis | source=raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md (4 Dec continuation page, dated 2026-12-04; reviewed 2026-12-05) | verified-by=— | date=2026-12-05 -->
# Awaitable Chain (call, coroutine, await, result)

**Insight:** calling an async function does not run it — it returns a **coroutine object**; the value only appears when you `await` that object, so the four-step chain *call → coroutine → await → result* is the whole of async plumbing.

## The chain

*"Call the function → Get the coroutine object → Await that → Wait for the result → Receive the actual result."*

The notebook's own example:

```python
def fetch_name() -> Awaitable[str]:
    return get_name()   # ← returns a coroutine

name = await fetch_name()   # → gives the string

async def get_name() -> str:
    return "Delight"
```

Two things are being taught at once:

- **`fetch_name` is a plain `def` that returns an awaitable.** It runs immediately and hands back a coroutine; the *caller* awaits. So `-> Awaitable[str]` is a claim about what the caller must do, and it is honest even though `fetch_name` itself is not `async`.
- **`get_name` is `async`** — calling it yields a coroutine, and its body only executes when awaited.

## The vocabulary, precisely

- **Coroutine** — the object an `async def` call returns. It is one *kind* of awaitable, and the specific one `await` drives.
- **Awaitable** — *"describes what the function gives back — it describes an object that can be awaited."* A broader category: futures, tasks, and coroutines all qualify. Annotating `-> Awaitable[str]` promises the caller may `await` it, not that it is a coroutine.
- **`await`** — suspends the current routine until the awaited object produces a value, then evaluates to that value.

## Why "await pauses the routine, not the application" (9 Dec)

The 4 Dec page states the ordering; the 9 Dec page states the consequence: *"await pauses the current routine, not necessarily the whole application; hence while waiting, Python can let other asynchronous tasks run."* That is what makes a blocking wait acceptable inside an agent loop — a pending permission decision or a queued steering note does not freeze every other run in the process.

## Failure regime

- **Forgetting `await`.** You get a coroutine object, which is truthy, non-`None`, and not the value: `if fetch_name():` is always true. Python warns ("coroutine was never awaited") in some paths and not others, which is why this bug ships.
- **Awaiting a non-awaitable.** A plain function that returns `str` cannot be `await`ed — a `TypeError` at runtime, which is exactly the class of error type hints do not catch ([[Type Hints Are Not Enforced at Runtime]]).
- **Awaiting the same coroutine twice.** A coroutine runs once; the second await raises. Cache the *result*, not the coroutine.
- **Blocking inside a coroutine.** A synchronous human-input call in an async resolver stalls the event loop — the chain is correct and the concurrency is gone ([[Permission Resolver (deferred decision)]]).

## My understanding

> **status=learner-note.** Verbatim notebook lines (4 Dec continuation page), code block as written.

- "Calling an async function gets you a coroutine to be awaited. Awaiting gets you the result. Awaitable describes what the function gives back — it describes an object that can be awaited."
- "Call the function → Get the coroutine object → Await that → Wait for the result → Receive the actual result."
- "`value… awaiting result on awaitable vs async: follow the call. Only a coroutine expression can both give out and take in.` `[?]`"

**Source framing:** the last line is a compressed fragment with `[?]` on the transcription; it is preserved rather than expanded. The `fetch_name` example is the learner's and is reproduced unchanged.

## Sources

- `raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md`, the 4 Dec continuation page ("awaitable mechanics"), reviewed 2026-12-05.
