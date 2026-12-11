<!-- provenance: status=synthesis | source=raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md (p. 2, dated 2026-12-02; reviewed 2026-12-03) | verified-by=— | date=2026-12-03 -->
# Event & Tagged Union (harness events)

**Insight:** the harness's history is a stream of **tiny immutable events**, each tagged with the shape it is, so the loop can dispatch on the kind instead of guessing — one closed union of notes, never a mutable state blob.

## The event

*"An event is a tiny immutable note about something that happened."*

Three properties, each doing work:

- **tiny** — an event records one occurrence, not a world state. Replay reads a sequence of small facts.
- **immutable** — you cannot edit history in place, so the only way to change what happened is to append another event. That is what makes an audit trail and a replayable loop the same structure.
- **a note about something that happened** — it is *past tense*. It is not an instruction, not a plan, and not the model's proposal.

The notebook's strikethrough is part of the record: `~~non-event/api~~` is crossed out and replaced by *"A tagged union of small events"*, with `State → ~~two-three~~ fields` `[?]` beside it. The learner's own correction is that the loop's currency is the event union, not a state object.

## The tagged union

*"A group of related data shapes with a tag that tells you which one you have. The `|` operator builds a union type."*

- The union is **closed**: model request, tool call, tool result, boundary, refusal — the set is declared, not open-ended.
- The **tag** is what makes dispatch exhaustive-ish: the loop switches on the tag ("handles every node kind one by one" — [[The 20-Line Agent Core]]).
- `|` composes rather than inherits: `Event = ModelRequest | ToolCall | ToolResult` is a type-level statement that these are the alternatives, with no shared base class required (compare [[Domain Entity vs Pydantic Model]] and [[Protocol (structural typing)]] for the same "shape over hierarchy" instinct).

## Why a union of events and not a state machine object

- **Dispatch is a lookup on the tag**, not an `isinstance` ladder scattered across the codebase.
- **Adding a kind is local**: one variant, one arm of the dispatch.
- **Every arm sees only the data its variant carries.** A tool-result arm cannot accidentally read request fields.

The catch is that the *union* is a design-time promise. Python will not check that the dispatch handles every variant — see [[Type Hints Are Not Enforced at Runtime]]; exhaustiveness is a tooling or test obligation, and a new variant that nobody dispatches on fails at runtime rather than at import.

## Failure regime

- **Mutable events.** Editing an event rewrites history; replay and audit stop agreeing with what the loop did.
- **A tag-free union.** Without a discriminant, dispatch degenerates into guessing by field shape, and two variants that happen to share fields are indistinguishable.
- **A new variant with no dispatch arm.** Nothing enforces exhaustiveness at runtime, so the loop falls through — usually silently, in a `match` with no default.
- **Fat events.** An event that carries the whole state turns the stream into a set of full snapshots: replay gets expensive and diffs become unreadable.

## My understanding

> **status=learner-note.** Verbatim notebook lines (2026-12-02 page), including the learner's own strikethrough correction.

- "~~non-event/api~~ A tagged union of small events"
- "An event is a tiny immutable note about something that happened. State → ~~two-three~~ fields `[?]`"
- "Tagged union → A group of related data shapes with a tag that tells you which one you have. The `|` operator builds a union type."
- "A model request step means the model `[steps?]` is about to choose what to do. The code handles every node kind one by one → that is with-route dispatch `[?]`"

**Source framing:** the note does not name the specific variants; the four examples above (request, tool call, result, boundary) are the ones the surrounding pages refer to, and they are marked as an illustration rather than a transcription. The `[?]` on "State → fields" is the transcription's.

## Sources

- `raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md`, p. 2 (dated "2nd December 2026"), reviewed 2026-12-03. The definitions of "event" and "tagged union" are the learner's; the replay/audit consequence is synthesis.
