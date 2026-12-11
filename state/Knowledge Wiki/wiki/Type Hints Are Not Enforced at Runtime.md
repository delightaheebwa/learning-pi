<!-- provenance: status=synthesis | source=raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md (p. 2, dated 2026-12-02; reviewed 2026-12-03) | verified-by=— | date=2026-12-03 -->
# Type Hints Are Not Enforced at Runtime

**Insight:** a Python type hint is a **note to tooling**, not a guard — the interpreter will happily run code that violates every annotation you wrote, so anything you actually need to hold must be checked by something that runs.

## The claim

*"Note: Python's runtime generally doesn't enforce type hints. It will still execute ~~with~~ without them; with the right tools, these hints can be read, flagged and set up in a way to halt execution."*

Read in two halves:

- **The runtime half:** hints are ignored at execution. `def f(x: int) -> str: return x` runs; a `list[str]` holding ints is still a list.
- **The tooling half:** hints are *readable data* (they live on `__annotations__`, and modern syntax evaluates to type objects), so a static checker, a test, or a runtime validator can read them and stop a run. The notebook's phrase for this is that hints can be *"read, flagged and set up in a way to halt execution"* — the halting is the tool's, not the interpreter's.

## Why it is load-bearing in this harness

Every "shape" decision in the notebook is downstream of this fact:

- A **Protocol** ([[Protocol (structural typing)]]) is a promise nothing enforces at runtime — an object "fits" because the checker says so, or because the test called the method.
- A **tagged union** ([[Event & Tagged Union (harness events)]]) is closed at design time; the interpreter will not tell you that a `match` arm is missing.
- **Validation has to be an explicit step.** Pydantic's validators, `Literal`, and `SecretStr` exist because the annotation alone buys nothing ([[BaseSettings (env-backed settings)]], [[Domain Entity vs Pydantic Model]]).
- **Slots** ([[Slots (fixed field storage)]]) fix *names*; hints fix nothing. They are different guarantees and it is easy to read one as the other.

## Failure regime

- **Trusting a signature as a runtime guarantee.** The most expensive version: code that "cannot" receive `None` because the annotation says `str`, then hits `None.strip()` in production, on data that crossed a boundary nobody validated.
- **Annotation-only contracts across a trust boundary.** Data arriving from a model, an env var, or a file is untyped text; if the only thing describing its shape is a hint, nothing has actually been checked.
- **A checker in CI and nowhere else.** That is a real guarantee for code paths you own, and none at all for values that arrive at runtime — the two need different mechanisms.

## My understanding

> **status=learner-note.** Verbatim notebook line (2026-12-02 page 2), struck-through words kept.

- "Note: Python's runtime generally doesn't enforce type hints. It will still execute ~~with~~ without them; with the right tools, these hints can be read, flagged and set up in a way to halt execution."

**Source framing:** the notebook states this as a caveat on the page about events and slots; the "why it is load-bearing" list above is synthesis connecting it to the pages that follow, and is labelled as such.

## Sources

- `raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md`, p. 2 (dated "2nd December 2026"), reviewed 2026-12-03.
