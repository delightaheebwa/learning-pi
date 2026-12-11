<!-- provenance: status=synthesis | source=raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md (9 Dec continuation page, dated 2026-12-09; reviewed 2026-12-10) | verified-by=— | date=2026-12-10 -->
# default_factory (fresh mutable defaults)

**Insight:** `Field(default_factory=list)` calls the factory **once per instance**; `tools = []` is one list shared by every instance — the bug is invisible until two agents mutate the same list, and the fix is a callable, not a copy.

## The bug

*"default_factory → A function that makes a fresh default value each time instead of sharing one object; e.g. a fresh new list every time you create a new Agent; Pydantic calls `list()` to create a fresh empty list."*

The notebook's own contrast:

```python
class Agent(BaseModel):
    tools: list = Field(default_factory=list)
# instead of:
class Agent(BaseModel):
    tools = []   # ← all agents would share the one list
# agent1 = Agent()   agent2 = Agent()
```

- `default_factory=list` stores a **reference to the callable**; the framework invokes it for each construction, so each instance gets its own empty list.
- `tools = []` evaluates the literal **once, at class definition**, and the resulting object becomes the default attribute value for every instance.
- Mutating `agent1.tools` therefore mutates `agent2.tools`. The symptom is cross-talk between agents — a tool registered on one shows up on another — and it appears only after two instances exist and one mutates.

## Validator: the other half of "declared in the class"

*"Validator → A function Pydantic calls after loading data, to check or tidy it up."*

Pairing the two makes the field lifecycle clear:

1. The field is declared (with a default and rules — [[BaseSettings (env-backed settings)]]).
2. Data is loaded.
3. **Validators run**, after loading: check, transform, or reject.
4. The model is now a validated object.

"After loading" is the load-bearing detail: a validator sees the already-parsed value, so it can enforce cross-field rules, but it cannot rescue input that failed type coercion — that failure happened earlier.

## Failure regime

- **Shared mutable defaults.** The class-level `[]` / `{}` above: the single most common instance-state bug in Python, and it is silent. (A dataclass with `field(default_factory=list)` is the same fix in the domain layer — [[Domain Entity vs Pydantic Model]].)
- **A factory that returns a singleton.** `default_factory=get_settings` returns *the same* settings object to every instance; the factory form looks fresh and behaves shared. Freshness is the factory's job, not the syntax's.
- **Validators with side effects.** A validator that writes a file, calls a service, or mutates a global runs on every load — including loads whose value is then discarded.
- **A validator used as a migration.** Silently coercing an old shape into a new one hides the fact that old data still exists; the coercion is invisible in the logs and permanent in the records.

## My understanding

> **status=learner-note.** Verbatim notebook lines and code (9 Dec continuation page), unchanged.

- "default_factory → A function that makes a fresh default value each time instead of sharing one object; e.g. a fresh new list every time you create a new Agent; Pydantic calls `list()` to create a fresh empty list."
- "class Agent(BaseModel): tools: list = Field(default_factory=list) # instead of: class Agent(BaseModel): tools = [] # ← all agents would share the one list"
- "Validator → A function Pydantic calls after loading data, to check or tidy it up."

**Source framing:** the notebook states the rule and one example; the cross-field/coercion ordering and the failure list are synthesis of standard Pydantic behaviour, labelled here.

## Sources

- `raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md`, the 9 Dec continuation page (top of page, before the "10th December 2026" header), reviewed 2026-12-10.
