<!-- provenance: status=synthesis | source=raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md (3 Dec continuation page, dated 2026-12-03; reviewed 2026-12-04) | verified-by=— | date=2026-12-04 -->
# Progressive Disclosure (skills tiers)

**Insight:** a skill is paid for in **three instalments** — a cheap tier that is always in context, an instruction tier opened when the skill is chosen, and a resource tier opened only when it is used — and the point of the split is that the expensive tier is never paid for a skill you did not need.

## The three tiers, as noted

The notebook's compressed line is: *"Skills are three tiers of progressive disclosure — learn the core that are cheap `[?]`, open to instructions, then open what it carries."*

Read as a ladder:

1. **The core, cheap tier** — what is always loaded: the skill's name and the one-line description that lets the model decide whether to open it. Cost: paid on every request, so it must be tiny.
2. **Instructions** — the body, opened when the skill is selected. Cost: paid once per selection.
3. **What it carries** — files, scripts, references, opened on execution. Cost: paid only by the run that needs it.

The notebook's `[?]` sits on "the core that are cheap", so the wording of tier 1 is the transcription's best reading, not a quotation.

## The size guidance

*"Anthropic guidance suggests keeping AGENTS.md under 300 lines (guard around 600) `[?]`, … 200 lines `[illegible middle]`."*

- The **300-line** figure is attributed to Anthropic guidance in the notebook and is flagged `[?]` — carried as the learner wrote it, unverified here.
- The neighbouring numbers ("600", "200") are legible but their referents are not: the transcription shows an illegible middle, so which number is a limit, a guard, or a different file's size cannot be recovered from the page. They are **not** merged into one "keep it under 300" rule.
- The principle behind the number is the one that survives: an always-loaded file is a **per-request tax**, so its length is a budget, not a style preference. Same argument as [[Compaction Boundary (tool-call pairing)]] from the other end — that page reclaims a window that filled up; this one avoids filling it.

## Failure regime

- **Tier 3 dumped into tier 1.** Every reference and script inlined into the always-loaded description: the model pays for every skill on every request and the disclosure is gone.
- **A tier-2 description that does not discriminate.** If two skills describe themselves the same way, selection is a coin flip and the wrong instructions get opened — a *retrieval* failure, not a writing failure.
- **A skill with no tier 3.** "Progressive" disclosure with nothing to open: the whole cost is paid at selection and the last rung is theatre.
- **A tier that is stale.** The description promises a capability the body no longer has; the model selects on the promise and fails inside.

## My understanding

> **status=learner-note.** Verbatim notebook lines (3 Dec continuation page, "Pydantic gets its first deep dive here"), `[?]` and `[illegible]` flags kept.

- "Skills are three tiers of progressive disclosure — learn the core that are cheap `[?]`, open to instructions, then open what it carries."
- "Anthropic guidance suggests keeping AGENTS.md under 300 lines (guard around 600) `[?]`, … 200 lines `[illegible middle]`."

**Source framing:** the three-tier *architecture* is a well-known pattern; the notebook records it in shorthand and the numbered description above is the standard reading of that shorthand, labelled as such. The line-count figures stay exactly as written, unresolved.

## Sources

- `raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md`, the undated 3 Dec continuation page that begins "with the result. Skills are three tiers…", reviewed 2026-12-04.
