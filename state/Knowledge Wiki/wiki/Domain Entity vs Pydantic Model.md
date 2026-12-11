<!-- provenance: status=synthesis | source=raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md (4 Dec page + continuation, dated 2026-12-04; reviewed 2026-12-05) | verified-by=— | date=2026-12-05 -->
# Domain Entity vs Pydantic Model

**Insight:** use **Pydantic at the boundary** — to validate, parse, and serialize data entering or leaving the system — and convert into **plain domain objects** for the business logic; the tool is chosen by where the data crosses a trust edge, not by taste.

## The two objects

*"A domain entity is a plain Python object that represents something meaningful in your application's business logic. A Pydantic model is a Python object primarily used for data validation, parsing, and serialization. Pydantic is particularly useful at application boundaries where data enters or leaves your system. So you don't necessarily need Pydantic everywhere; instead you can use Pydantic to validate incoming data and then convert it into a domain entity."*

| | Domain entity | Pydantic model |
|---|---|---|
| Purpose | behaviour and invariants of the business | validate/parse/serialize at an edge |
| Input | trusted, already-shaped data | arbitrary bytes, JSON, env, model output |
| Failure of interest | an invalid state being constructed | a malformed payload being accepted |
| Typical construction | `@dataclass` (frozen, slotted) | `BaseModel` / `BaseSettings` |

## Dataclasses are the domain side

*"Dataclass → a decorator that writes the boring setup code for a container of data."* The notebook's harness uses them where the object is internal and trusted:

*"A permission request is a domain entry — a frozen, slotted dataclass, not a Pydantic model."*

That single choice is the whole doctrine in miniature: the permission request is constructed by the harness from data the harness already validated, then passed around immutably. Adding Pydantic there would buy validation the harness does not need, at the cost of coercion surprises and a serialization concern leaking into the core ([[Slots (fixed field storage)]], [[object.__setattr__ (frozen-object bypass)]]).

## The trade, stated as consequences

- **Pydantic everywhere** ⇒ domain code depends on a validation framework; field coercion ("5" → 5) silently rewrites business data; every internal constructor becomes a parse.
- **Dataclasses everywhere** ⇒ nothing validates at the edges: model output, env vars, and files enter as whatever they happen to be, and the failure surfaces deep inside logic ([[Type Hints Are Not Enforced at Runtime]]).
- **Both, in order** ⇒ validate → convert → work. The conversion is where you make the trust decision explicit, and it is the only place that needs to know both shapes.

## Where Pydantic already earns its keep in this harness

- Configuration ([[BaseSettings (env-backed settings)]]).
- Model output contracts — see [[JSON Schema Validation & Retry (Pydantic + Instructor)]] and [[Structured Outputs (JSON contract)]].
- Anything whose schema is also the wire format.

## Failure regime

- **Validators used as business rules.** A `@validator` that encodes policy makes the rule invisible outside the model and un-runnable outside a parse.
- **Coercion mistaken for validation.** Pydantic's lenient mode turns `"5"` into `5` and `1` into `True`; for an internal entity that is a silent rewrite, not a check.
- **One object doing both jobs.** The entity grows `model_dump()` and optional fields "for the API", and the domain slowly becomes a DTO.
- **A conversion that skips the check.** Building the entity straight from the payload "because the fields match" — the boundary exists, the validation does not.

## My understanding

> **status=learner-note.** Verbatim notebook lines (4 Dec page and continuation), in order.

- "A permission request is a domain entry — a frozen, slotted dataclass, not a Pydantic model."
- "Dataclass → a decorator that writes the boring setup code for a container of data."
- "A domain entity is a plain Python object that represents something meaningful in your application's business logic. A Pydantic model is a Python object primarily used for data validation, parsing, and serialization. Pydantic is particularly useful at application boundaries where data enters or leaves your system. So you don't necessarily need Pydantic everywhere; instead you can use Pydantic to validate incoming data and then convert it into a domain entity."

**Source framing:** the notebook's parenthetical `[Dependencies passed into the agent?]` beside the permission-request line is a question the learner left open; it is not resolved here. The comparison table and the consequence list are synthesis from the learner's own distinction.

## Sources

- `raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md`, p. 4 and the 4 Dec continuation page, reviewed 2026-12-05.
