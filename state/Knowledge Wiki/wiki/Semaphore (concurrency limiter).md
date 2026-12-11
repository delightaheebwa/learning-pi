<!-- provenance: status=synthesis | source=raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md (3 Dec continuation page; restated on the 10 Dec page; reviewed 2026-12-04) | verified-by=— | date=2026-12-04 -->
# Semaphore (concurrency limiter)

**Insight:** a semaphore is a **counter of jobs in flight** — acquire before starting work, release when it ends — so the limit is on *concurrency*, not on how much work is queued or how fast it is submitted.

## The definition, as noted

*"Semaphore → A counter that limits how many jobs may run at the same time."*

The mechanics the definition implies:

- Each `acquire` decrements the counter; when it reaches zero, the next acquire **waits** rather than failing.
- Each `release` increments and wakes one waiter.
- Waiting is the feature: a bounded-but-queued fan-out, not a bounded-and-dropped one.

The 10 Dec page gives the concrete instance: a fan-out **"under a semaphore of four"** — at most four children running at once, with the rest queued (see [[Subagent Fan-out (gather and budget)]]).

## What it is not

- **Not a rate limiter.** It caps simultaneous jobs, not jobs per second; four slots can still issue hundreds of requests a minute.
- **Not a queue bound.** The waiting set is unbounded — 500 queued children behind four semaphores is a memory and latency problem, not a rejection.
- **Not a timeout.** A job that hangs holds its slot forever; the semaphore has no opinion about duration.

## Failure regime

- **No bound at all.** An unbounded `gather` over N prompts fires N requests: provider rate limits, connection exhaustion, and a thundering herd on the same files.
- **Semaphore of one.** Technically correct and completely defeats the point — a fan-out serialized behind a counter.
- **Acquire on the wrong scope.** Taking the slot for the whole turn instead of the task, or releasing before the work finishes: the counter becomes a lie, and the failure surfaces as intermittent overload.
- **Nested fan-out through one semaphore.** A child that fans out again can deadlock against its parent's slots if the parent holds a slot while waiting on children.
- **Choosing the number by taste.** Four is a claim about provider limits and local CPU; it should be traceable to one of them.

## My understanding

> **status=learner-note.** Verbatim notebook line (3 Dec continuation page).

- "Semaphore → A counter that limits how many jobs may run at the same time."

**Source framing:** the notebook gives only the definition, plus the "semaphore of four" instance ten pages later. The "not a rate limiter / not a queue bound" distinctions and the failure list are synthesis, marked here rather than presented as the learner's model.

## Sources

- `raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md`, 3 Dec continuation page (definition) and the 10 Dec continuation page (the four-slot instance), reviewed 2026-12-04.
