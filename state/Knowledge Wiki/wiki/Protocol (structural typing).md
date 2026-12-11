<!-- provenance: status=synthesis | source=raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md (undated page assigned 2026-12-08 by continuity; reviewed 2026-12-09) | verified-by=— | date=2026-12-09 -->
# Protocol (structural typing)

**Insight:** a `Protocol` describes **the methods an object must have** without requiring a shared base class — inheritance is for shared implementation, Protocol is for a shared interface — and, like every Python annotation, nothing enforces it at runtime.

## The definition

*"Protocol → A description of the methods an object must have, without needing to inherit from a special base class. Protocol is structural typing so no special base class is needed. Use inheritance when you want shared implementation and Protocol when you want a shared interface."*

The decision rule, which is the durable part:

| You want | Use | Why |
|---|---|---|
| shared behaviour (code reuse) | **inheritance** | the base class *is* the implementation |
| a contract multiple unrelated objects satisfy | **Protocol** | the contract is *shape*, and the objects have nothing else in common |

The harness's case is the second: *"`class SandboxBackend(Protocol)` — The backend is a Protocol, and an object fits if it has the required methods."* A local executor, a container executor, and a hosted executor share no implementation; they share `exec`.

## The interface, declared not implemented

*"`async def exec(self, *args: str, timeout=None) -> ExecResult` — this means we're declaring the method's interface without implementing its actual behavior."*

- `self` — *"refers to the current instance of the class"*; it gives the method access to the object's attributes and other methods.
- `*args: str` — *"allows a function or method to accept a variable number of positional arguments; they are collected into a tuple."* So a command is passed as a sequence of already-split words, not as one string to re-parse. That is a small but real design decision: no quoting layer at this boundary.
- `timeout=None` — keyword-only by position in the signature, with "no limit" as the default.
- `-> ExecResult` — the return is a structured result, not text: exit status, output streams, and whatever the caller needs to decide next.

The notebook adds a fragment about Pydantic AI *"given automatically parses backend as list `[?]`"* — flagged and unresolved; it is not used here.

## Runtime reality

A Protocol is **structural typing checked by tooling**, not by the interpreter: an object "fits" because a checker says so, or because the method it needs is called at runtime. There is no `isinstance` guarantee, no import-time check ([[Type Hints Are Not Enforced at Runtime]]). The practical consequences:

- the contract is enforced by tests that actually call each backend;
- a `typo`'d method name is an `AttributeError` at call time, not a load-time error;
- `@runtime_checkable` exists, but it only checks that the *names* exist — not their signatures.

## Failure regime

- **A Protocol promising too much.** Ten methods means every implementer stubs eight; the interface stops describing the job and starts describing one implementation.
- **Inheriting a Protocol for shared code.** Protocols carry no implementation by design; the shared code ends up in a base class after all, and the Protocol becomes decoration.
- **Relying on structural fits at runtime.** `hasattr`-style duck typing and Protocol annotations look the same to the interpreter; only one of them is checked.
- **An interface that leaks one backend.** Adding a `container_id` parameter to `exec` makes the local backend pretend to have one — the seam is now container-shaped ([[Executor Seam & Backend Swap]]).

## My understanding

> **status=learner-note.** Verbatim notebook lines (the undated page assigned 2026-12-08, and the 9 Dec page that continues it).

- "Protocol → A description of the methods an object must have, without needing to inherit from a special base class. Protocol is structural typing so no special base class is needed. Use inheritance when you want shared implementation and Protocol when you want a shared interface."
- "`class SandboxBackend(Protocol)` → The backend is a Protocol, and an object fits if it has the required methods. Protocol is structural typing so no special base class is needed."
- "`async def exec(self, *args: str, timeout=None) -> ExecResult` — this means we're declaring the method's interface without implementing its actual behavior. self refers to the current instance of the class. … self gives the method access to the object's attributes and other methods. `*args` allow a function or method to accept a variable number of positional arguments; they are collected into a tuple."

**Source framing:** the page carrying the main definition has **no date header**; it is grouped as **2026-12-08 by continuity** (it begins mid-sentence, continues the 5 Dec page, and is continued by the 9 Dec page's top half). The inheritance-vs-Protocol rule is repeated verbatim twice in the notebook and both instances are the same claim.

## Sources

- `raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md`, the undated page assigned **2026-12-08** (between the 5 Dec and 9 Dec dated pages), reviewed 2026-12-09.
