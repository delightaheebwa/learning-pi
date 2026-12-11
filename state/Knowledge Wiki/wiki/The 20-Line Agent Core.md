<!-- provenance: status=synthesis | source=raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md (pp. 1–2, dated 2026-12-02; reviewed 2026-12-03 per the learner's backdating request) | verified-by=— | date=2026-12-03 -->
# The 20-Line Agent Core

**Insight:** an agent is a loop that asks the model what to do next and an outer harness that owns every pause; the loop itself is about twenty lines, and everything that *feels* like an agent — tools, context, permissions — is glue hung on its boundaries.

## The loop, as the notebook states it

The 2 Dec page opens with the library, not the concept:

- **Pydantic AI** — *"the library that runs the loop so we don't rewrite what goes in and out of the model"*. The reason it exists is that the model interface (messages in, a chosen action out, a step result back) is the same in every project; rewriting it per app is how harnesses drift apart.
- `async with` opens a **managed run** — the library's own loop, with setup and teardown owned by the context manager. The notebook's `it-0` `[? likely: iter()]` marks the run object as the thing you iterate.
- `async for node in run` **steps the graph one node at a time**. Pausing, resuming, and interpreting each step only become possible because the loop is exposed as a sequence rather than run to completion behind one call.
- A **model-request step** is the node where the model is about to choose what to do. The harness handles every node kind one by one (the notebook's "with-route dispatch" `[?]`), which is the same shape as the tagged union in [[Event & Tagged Union (harness events)]].

## Boundary: the safe pause point

A **Boundary** is *"a safe pause point in the loop where the harness can step in"*. This is the load-bearing idea of the whole build: the harness does not watch the model, it interposes at declared points. Every later feature in this notebook is an interposition:

- steering and the three input verbs ([[Loop Verbs (Steer, Allow, Abort)]]) — a boundary is where an instruction can be delivered;
- permissions ([[Permission Resolver (deferred decision)]]) — a boundary is where a call can be held for a decision;
- compaction ([[Compaction Boundary (tool-call pairing)]]) — a boundary is where history can be rewritten without splitting a call from its result;
- tool execution ([[Executor Seam & Backend Swap]]) — a boundary is where text becomes a process.

## Ownership: who owns what

- **The harness owns the loop.** It decides when to ask, when to pause, what to do with a refusal, and when to stop.
- **The model proposes the next action.** Its contribution is a proposal — which tool, which arguments — not control flow.
- Everything else the notebook lists as agent-like (tools, context, permissions) is **glue around that 20-line core**, not part of it.

That split is what makes the rest of the notebook small: harness behaviour is a set of patches on a loop whose two responsibilities are already separated. Compare [[Workflow vs Agent vs Compound AI System]] — the same axis (who decides the steps) reappears at the system level.

## Failure regime

- **No boundary in the loop.** If a run cannot pause, no approval, steer, or abort exists — you get a single uninterruptible call whose only failure mode is "wait for it and inspect afterwards".
- **Model-owned control flow.** If the model's proposal *is* the next step rather than a proposal the harness routes, retries, ordering, and budget cannot be guaranteed by the code.
- **A rewritten loop per app.** Two harnesses that reimplement "what goes in and out of the model" diverge on exactly the details (message shapes, tool-result formatting) that the model is most sensitive to.
- **Boundaries placed for convenience.** A boundary that does not sit where a call and its result are still together cannot support compaction, and one placed mid-tool cannot support abort — the boundary's *position* is a design decision, not an implementation detail.

## My understanding

> **status=learner-note.** The learner's notebook lines, transcribed verbatim (uncertain readings flagged as in the source; nothing paraphrased).

- "Pydantics AI → the library that runs the loop so we don't rewrite what goes in and out of the model"
- "`async with` opens a managed run; `it-0` `[? likely: iter()]` is the library's own loop."
- "`async for node in run` lets us step the graph one at a time `[?]`; the generator runs after async handle `[illegible fragment]`"
- "A model request step means the model `[steps?]` is about to choose what to do. The code handles every node kind one by one → that is with-route dispatch `[?]`"
- "Boundary → a safe pause point in the loop where the harness can step in."
- "The harness owns the loop; the model proposes the next action."
- "Everything that feels like an agent — tools, context, permissions — is glue around that 20 line core."

**Source framing:** the "20 line" count is the learner's own title for the page ("By the 20 line Agent"); it is a claim about how little the *core* needs, not a line count of any library. The two `[?]` markers are the transcription's, kept deliberately — the notebook's shorthand ("with-route dispatch", "`it-0`") has no confirmed referent.

## Sources

- `raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md`, pp. 1–2 (dated "2nd December 2026"), reviewed 2026-12-03 per the learner's backdating instruction. The library description is the learner's; the "every later feature is an interposition at a boundary" reading is synthesis and is labelled as such above.
