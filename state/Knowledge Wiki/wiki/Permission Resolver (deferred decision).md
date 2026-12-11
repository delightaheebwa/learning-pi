<!-- provenance: status=synthesis | source=raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md (4 Dec page, dated 2026-12-04; reviewed 2026-12-05) | verified-by=— | date=2026-12-05 -->
# Permission Resolver (deferred decision)

**Insight:** the permission resolver is a **callable that returns a decision, and an awaitable one at that** — `Callable[[PermissionRequest], Awaitable[PermissionDecision]]` — because a permission decision may need a human, and a plain function call cannot wait.

## The type

*"Permission resolver = `Callable[[PermissionRequest], Awaitable[PermissionDecision]]`. The other helper decides whether a tool call is allowed; it may need to wait, so it is async. `Awaitable[...]` marks a value you must use with await."*

Piece by piece:

- **`Callable[[X], Y]`** — *"In Python, Callable is a type hint used to describe functions."* The bracketed list is the parameters, the last item is the return type: `Callable[[Event, Event], None]` describes *"a function taking an event and returning nothing"* (the notebook's own tally says two parameters for one event — kept as written).
- **`PermissionRequest`** is the input: a domain record describing the call being proposed ([[Domain Entity vs Pydantic Model]] — the notebook says it is a **frozen, slotted dataclass, not a Pydantic model**).
- **`Awaitable[PermissionDecision]`** is the output shape: you must `await` it to get the verdict ([[Awaitable Chain (call, coroutine, await, result)]]).
- **Why async:** deciding may mean *asking*, and asking takes human time. A synchronous resolver could only answer from policy.

## Why a plain function call cannot do this

*"A plain Python function call would run immediately and crash on error. It cannot wait for a human or pause for approval. So the call should be deferred and checked, can pause for approval and come back as text through ModelReply so the model can try again."*

The chain the notebook lays out:

1. The model proposes a tool call.
2. The harness **defers** it — the call is not invoked as a function at that moment.
3. It **checks** — the resolver produces `PermissionDecision`.
4. On denial, the outcome returns to the model **as text through `ModelReply`**, so the model can try something else instead of crashing.

Step 4 is the design insight: a refusal is *information*, not an exception. Throwing would end the turn; returning text lets the agent adapt, which is the whole reason a refusal belongs inside the loop rather than around it.

## Failure regime

- **A blocking resolver.** `input()` inside an `async def` freezes the event loop — every other run in the process stalls while one awaits a human.
- **Fail-open by omission.** A resolver with a bare `except: return allow` converts every resolver bug into a granted permission.
- **Swallowing the denial.** Raising instead of returning text costs the model its chance to re-plan; the turn dies with a stack trace and the user sees a failure instead of a refusal.
- **The resolver as the only guard.** It decides *whether* to run, not *what* may run: a call that is allowed still needs an execution boundary ([[Sandbox as an Execution Boundary]]) and a legality check on its arguments ([[Tool Use — Anatomy of a Call]]).
- **Policy in two places.** Allow-lists in the resolver and `allowed-tools` in the file frontmatter ([[YAML Frontmatter & the allowed-tools Gate]]) disagree, and the wider one wins at runtime.

## My understanding

> **status=learner-note.** Verbatim notebook lines (4 Dec page).

- "In Python, Callable is a type hint used to describe functions. `Callable[[Event, Event], None]` describes a function taking an event and returning nothing. One helper is a function that receives events when something happens."
- "Permission resolver = `Callable[[PermissionRequest], Awaitable[PermissionDecision]]`. The other helper decides whether a tool call is allowed; it may need to wait, so it is async. `Awaitable[...]` marks a value you must use with await."
- "A plain Python function call would run immediately and crash on error. It cannot wait for a human or pause for approval. So the call should be deferred and checked, can pause for approval and come back as text through ModelReply so the model can try again."

**Source framing:** the notebook's `Callable[[Event, Event], None]` example names two parameters while describing one event; transcribed verbatim, not corrected. "Came back through `ModelReply`" is the notebook's name for the return path; it is kept as written.

## Sources

- `raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md`, p. 4 ("4th December 2026"), reviewed 2026-12-05. `AgentBackend` in [[The 20-Line Agent Core]] is where this resolver is carried.
