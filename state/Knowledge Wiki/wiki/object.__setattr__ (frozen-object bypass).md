<!-- provenance: status=synthesis | source=raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md (3 Dec, 9 Dec and 10 Dec pages; reviewed 2026-12-11) | verified-by=— | date=2026-12-11 -->
# object.__setattr__ (frozen-object bypass)

**Insight:** `object.__setattr__` is the **low-level write path** — it sets an attribute while bypassing the object's normal restrictions, which is exactly what a frozen model's own initialiser needs, and exactly what breaks the freeze when called from outside.

## What it does

*"a low-level way to set a value on a frozen object while it is being built; a Python function that sets an attribute (property) on an object directly, bypassing the object's normal attribute setting restrictions. e.g. `object.__setattr__(user, "name", "Peter")`. It is used when normal assignment is restricted or when implementing custom descriptor behaviour."*

Three situations the notebook names:

1. **Inside a frozen object's `__init__`.** A frozen dataclass/Pydantic model blocks `self.x = ...`; `object.__setattr__(self, "x", value)` writes the field anyway. This is the legitimate use: the constructor is *establishing* the invariant, not violating it.
2. **Custom descriptor behaviour.** A descriptor's `__set__` may need to write the underlying attribute without recursing into itself.
3. **A run counter that must change after a run.** *"your agent's internal runner needs to update the run counter after completing a run"* — a field that is logically mutable on an otherwise frozen object.

## The permission-rules example (10 Dec)

```python
object.__setattr__(self, "allow_rules", self.parse_rules(self.allow))
```

*"calculates the agent's permission rules from self.allow and stores the result in an attribute called allow_rules."*

Read carefully, this is the **derived-field-in-the-constructor** pattern: `allow` is the input the user supplies, `allow_rules` is the parsed form, computed once at build time and then frozen with everything else. Without the bypass, the frozen model could not compute its own fields.

## Why it is a hazard, not a hack

- **Frozen is a property of the normal path.** It stops accidental writes; it does not make the object immutable in the language's sense. Anything with a reference can still write it.
- **Every use is an audit question.** Constructors and `__post_init__` are defensible; a helper function reaching in to "fix" a frozen config is indistinguishable from a bug, because it leaves no trace.
- **It bypasses validation.** A Pydantic model's normal assignment path may run validators; `object.__setattr__` does not. Values written this way can violate the model's declared types.

## Failure regime

- **Writing from outside the object.** A caller patches a frozen config field mid-run: the invariant other code relies on is now false, and nothing in the type or the freeze said so.
- **Writing before the fields exist.** The bypass does not run defaults or init order, so a field written this way can skip the initialisation of anything derived from it.
- **Using it as a general setter.** If a field needs to change, that is a statement about the design (it should not be frozen, or it should be a separate mutable record); reaching for the bypass hides the decision.
- **Trusting the freeze as a security boundary.** It is a discipline, not an enforcement mechanism.

## My understanding

> **status=learner-note.** Verbatim notebook lines across the three date groups, in order.

- (3 Dec) "`model_fields_set` shows what the user supplied, and `object.__setattr__` helps on frozen models."
- (9 Dec) "`object.__setattr__` → a low-level way to set a value on a frozen object while it is being built; a Python function that sets an attribute (property) on an object directly, bypassing the object's normal attribute setting restrictions. e.g. `object.__setattr__(user, \"name\", \"Peter\")`. It is used when normal assignment is restricted or when implementing custom descriptor behaviour; e.g. your agent's internal runner needs to update the run counter after completing a run."
- (10 Dec) "`object.__setattr__(self, \"allow_rules\", self.parse_rules(self.allow))` calculates the agent's permission rules from self.allow and stores the result in an attribute called allow_rules."

**Source framing:** the notebook records the mechanism and two uses (a run counter, derived permission rules). The "audit question" framing and the validation-bypass risk are synthesis.

## Sources

- `raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md` — 3 Dec continuation page, the 9 Dec continuation page ("Pydantic calls `list()`…" block), and the 10 Dec continuation page. Reviewed 2026-12-11 (the latest group's review date).
