<!-- provenance: status=synthesis | source=raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md (9 Dec page + its continuation, dated 2026-12-09; reviewed 2026-12-10) | verified-by=— | date=2026-12-10 -->
# Context Engineering (four components)

**Insight:** the context window, memory, skills, and LSP are four ways of **spending the same budget**, and the discipline is a two-threshold compaction policy plus a loader that decides what enters the window at all.

## The four components

*"Four components work together here — the context window itself, memory, skills, and LSP."*

| Component | What it contributes | Where it lives |
|---|---|---|
| **Context window** | the budget itself; everything else is a claim on it | the model call |
| **Memory** | what the run or the project knows from before | files read by the loader ([[Agent Memory Types]]) |
| **Skills** | instructions opened on demand | tiered files ([[Progressive Disclosure (skills tiers)]]) |
| **LSP** | what the code *is* — types, references, diagnostics — supplied by tooling rather than by prose | a language server |

The unifying move: none of these is "a feature", each is a decision about **what occupies the window**. That is why the failure of any one of them looks like a model failure.

## The two thresholds

*"Around the first threshold we micro compact — bulky tool outputs become short placeholders. Around the second we do a full compaction, building a condensed prefix plus the recent tail, with a boundary that keeps every tool call paired with its result."*

- **Threshold 1 → micro-compaction.** Cheap, targeted at the biggest messages: old tool outputs become placeholders.
- **Threshold 2 → full compaction.** The prefix is condensed, the recent tail is kept verbatim, and the cut respects tool-call pairing.

Both the mechanic and the boundary rule are on [[Compaction Boundary (tool-call pairing)]]; what belongs here is the **ordering** — placeholder first, summarize only if that was not enough.

## The loader

*"There are two filenames the loader looks for — AGENTS_FILENAME and MISSION_FILENAME. A module constant is just a name bound to a value."*

- **Two constants**, not two magic strings scattered in code: the loader's contract is a pair of *names*, and a module constant binds each name once so the loader and the tests agree about it.
- *"files.py = finding memory files; settings.py = configuring memory limits."* The split is the load-bearing part: **discovery** (which files exist, which one wins) is separated from **policy** (how much memory may be held). Fusing them makes the limits untestable, and makes a file-layout change look like a budget change.

## Failure regime

- **Compaction only when it overflows.** By then the request that filled the window has already failed; both thresholds are early-warning thresholds.
- **A filename constant in two places.** The constant changes, one call site still holds the literal, and the loader silently finds nothing — an empty memory with no error.
- **Discovery fused with limits.** `files.py` deciding "this file is too big to load" hides a policy in an I/O module; the failure reads as "the file is missing".
- **Context treated as free.** Four components each adding "a bit" is how a window fills: the budget is shared, so one component's growth is another's loss.
- **LSP assumed to be free too.** Diagnostics and symbol tables are prompt material; they cost tokens like everything else, and they are the component most often added without a budget.

## My understanding

> **status=learner-note.** Verbatim notebook lines (9 Dec page and its continuation).

- "Four components work together here — the context window itself, memory, skills, and LSP."
- "Around the first threshold we micro compact — bulky tool outputs become short placeholders. Around the second we do a full compaction, building a condensed prefix plus the recent tail, with a boundary that keeps every tool call paired with its result."
- "There are two filenames the loader looks for — AGENTS_FILENAME and MISSION_FILENAME. A module constant is just a name bound to a value."
- "files.py = finding memory files; settings.py = configuring memory limits."

**Source framing:** the notebook lists the four components and the two thresholds; the table's "what it contributes" column and the "none of these is a feature" reading are synthesis. The LSP row is the thinnest in the notes — one word, no mechanism — and nothing further is claimed for it here.

## Sources

- `raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md`, the "9th December 2026 — Context Engineering" page and the continuation page that follows it, reviewed 2026-12-10.
