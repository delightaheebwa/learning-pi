<!-- provenance: status=synthesis | source=raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md (p. 2, dated 2026-12-02; reviewed 2026-12-03) | verified-by=— | date=2026-12-03 -->
# Slots (fixed field storage)

**Insight:** slots **fix** which fields a class has — storage is laid out ahead of time, so instances carry no attribute dictionary and you cannot add a field that was not declared.

## What the note claims

*"Slots → a memory-saver setting that fixes exactly which fields a class has. With slots, every object gets predefined storage, searching for the attributes declared in the class. You cannot add undeclared attributes."*

Three claims, in increasing order of importance:

1. **Memory.** Predefined storage per instance, no per-object dict of attribute names to values — the saving is per instance, which is why it matters for thousands of small dataclasses.
2. **Fixed shape.** The set of fields is decided by the class, not by whatever got assigned first. Two instances of the same class have the same layout.
3. **Closed.** Assigning an undeclared attribute raises instead of silently growing the object.

The page also carries the learner's own crossed-out line, `~~flexible dictionaries → slot~~` `[?]` — i.e. the correction that a slot is not "a dictionary with another name".

## Why a harness cares

The frozen-slotted dataclass is the harness's favourite container (see [[Domain Entity vs Pydantic Model]]): a permission request, an event, or an executor result is a fixed, small, immutable record. Slots is the half of that story that keeps the records cheap and the shape closed; `frozen=True` is the half that keeps them immutable.

## What slots does *not* do

- **It does not check types.** A `str`-annotated slot accepts an `int`. Slots fixes *names*, not values — that job belongs to a validator (see [[default_factory (fresh mutable defaults)]] for the validator half, and [[Type Hints Are Not Enforced at Runtime]] for why nothing else does it).
- **It does not make the object immutable.** Assignment to a declared field still works unless frozen.
- **It does not survive carelessly into subclasses.** A subclass that declares no slots of its own reintroduces per-instance storage; the fixed layout is per class, not inherited by default.

## Failure regime

- **Adding a diagnostic field at runtime.** The pattern that makes slots safe (closed shape) is exactly what breaks ad-hoc instrumentation: `obj.debug_trace = ...` raises. Instrument by wrapping, not by sprinkling attributes.
- **A model that expects to deserialize into an open object.** Anything that builds attributes from a dict of unknown keys will fail loudly — usually a good failure, occasionally a migration cost.
- **Using slots as validation.** It fixes the field *set*; the fields can still hold garbage.

## My understanding

> **status=learner-note.** Verbatim notebook line (2026-12-02 page 2).

- "Slots → a memory-saver setting that fixes exactly which fields a class has. With slots, every object gets predefined storage, searching for the attributes declared in the class. You cannot add undeclared attributes. ~~flexible dictionaries → slot~~ `[?]`"

**Source framing:** the note calls slots "a memory-saver setting" — that is the reason the learner recorded, and it is the least of the three properties for harness code; the closed-shape property is what the rest of the notebook leans on. Both are stated; neither is a correction of the other.

## Sources

- `raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md`, p. 2 (dated "2nd December 2026"), reviewed 2026-12-03. The definitions are the learner's; the "what slots does not do" section is standard Python behaviour, marked as synthesis.
