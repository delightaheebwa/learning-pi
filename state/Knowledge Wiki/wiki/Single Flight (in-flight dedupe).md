<!-- provenance: status=synthesis | source=raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md (10 Dec continuation page, dated 2026-12-10; reviewed 2026-12-11) | verified-by=— | date=2026-12-11 -->
# Single Flight (in-flight dedupe)

**Insight:** single flight makes **duplicate requests share one piece of work while it is running** — the second caller waits on the first's result instead of starting a second attempt.

## The definition

*"Single flight: making sure duplicate requests share one piece of work instead of doing it twice."*

The mechanics the definition implies:

- A key identifies the work (the same file, the same query, the same subagent prompt).
- The first caller for a key **starts** the work and registers it as in flight.
- Later callers for the same key **await the same future** rather than starting their own.
- When the work completes, every waiter receives the one result — and the in-flight entry is removed.

## What it is not

- **Not a cache.** A cache answers *after* the work finished; single flight collapses work that is *currently* happening. Two calls a second apart: a cache serves the second from the stored result, single flight only helps if the first is still running.
- **Not a mutex on the resource.** It deduplicates identical work, not access to a shared file; two different keys can still hit the same disk.
- **Not idempotency.** It reduces the chance of a duplicate side effect; it does not make a repeated call safe.

## Why a harness wants it

Fan-out is the natural habitat: several children independently ask for the same file, the same symbol, or the same search, and without dedupe the harness pays n times for one answer — the exact cost fan-out was supposed to control ([[Subagent Fan-out (gather and budget)]]). It also matters at the tool boundary: two near-simultaneous tool calls for the same resource become one execution.

## Failure regime

- **The wrong key.** Keying on the caller instead of the work dedupes nothing; keying on the work but ignoring a parameter (the prompt's *variant*) makes different requests share an answer — the worst possible outcome, because it is silently wrong rather than slow.
- **No timeout on the shared flight.** One hung worker holds every duplicate caller; a single slow request becomes an outage for that key.
- **Used as a cache.** After the flight lands, the next request re-does the work; if the caller expected caching, it sees the same cost it was trying to avoid.
- **Sharing errors.** If the shared flight fails, every waiter gets the same error object; retry-once logic then retries n times against a shared failure unless the error is handled once.
- **Unbounded key growth.** Keys that never get cleaned up (a flight that neither completes nor times out) leak memory and turn the dedupe table into a stuck registry.

## My understanding

> **status=learner-note.** Verbatim notebook line (10 Dec continuation page).

- "Single flight: making sure duplicate requests share one piece of work instead of doing it twice."

**Source framing:** the notebook gives the definition only — no key, no timeout, no failure path. The mechanics, the cache distinction, and the failure list are synthesis of the standard pattern, marked as such.

## Sources

- `raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md`, the 10 Dec continuation page (single flight / fan-out budget), reviewed 2026-12-11.
