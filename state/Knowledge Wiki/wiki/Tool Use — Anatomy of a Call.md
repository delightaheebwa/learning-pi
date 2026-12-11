<!-- provenance: status=synthesis | source=raw/sources/2026-12-10 - handwritten-notes - aposd-ch1-transformers-llm-agent-builders.md ("LLMs for Agent Builders", Lecture 2, p. 8) | verified-by=— | date=2026-12-10 -->
# Tool Use — Anatomy of a Call

**Insight:** a tool call is not one model output, it is a **four-stage pipeline with a boundary in the middle**: the model *selects* a tool and *fills* typed arguments, then the surrounding system *validates* the arguments against the schema and *executes* them in a sandbox, returning the result into context. The model's authority stops at the argument boundary — which is exactly why the last two stages have to belong to the harness.

## The anatomy, as the lecture lays it out

The learner's chain (p. 6):

> "Tool Use: Anatomy of a call: Select (which tool from schema in route?) → Arguments (typed fields filled for the task) → Validate (schema check, confirmed decoding) → Execute (sandboxed, result returned to context)"

| Stage | Who acts | Failure it can produce |
|---|---|---|
| **1. Select** | model, over a *route* of tool schemas | plausible-but-wrong tool; the hard case is two tools whose descriptions overlap |
| **2. Arguments** | model, filling typed fields | missing field, wrong type, invented value (schema-legal, semantically false) |
| **3. Validate** | harness | a validator that only checks shape passes a wrong value; a validator that is absent converts an error into an action |
| **4. Execute** | harness, **sandboxed** | side effects: a correct call can still be a destructive one |

- **The word "typed" at stage 2 is load-bearing.** Arguments are a [[Structured Outputs (JSON contract)]] problem wearing different clothes: the app wants a value of a type, the model emits a string, and the same ladder applies (prompt → JSON mode → schema mode → masking). The note's "confirmed decoding" is almost certainly **constrained decoding** — the technique that makes a malformed argument structurally impossible, per [[Constrained Decoding (parser-state masking)]] — and that reading is the one consistent with the rest of the lecture.
- **Stage 3 is not redundant with stage 2.** Constrained decoding guarantees *legality*, never *truth*: `{"amount": 9000}` is a legal argument and a wrong one. As the structured-outputs work in this wiki concluded, the ground-truth comparison has to sit outside the output path.
- **Stage 4's sandbox is the actual safety boundary.** Everything before it is text; execution is where a mistake becomes an event. That is also why "the result returned to context" is a design decision and not a plumbing detail — it is an unsupervised string entering the model's prompt (see [[RAG as a Workflow]] for the same hazard on the retrieval side).
- **Selection is the stage with no schema.** Stages 2–4 have formal checks; "which tool from the schema in route" is a judgement over natural-language descriptions, which is why tool *naming* and description quality move reliability more than people expect.

## Enrichment 2026-12-11: what stage 4 actually is (build side)

The learner's later notebook pages build the stage this anatomy leaves as one word. "Execute (sandboxed)" decomposes into three durable pieces, each with its own page:

- **The execution boundary** — a sandbox changes *where* the command runs and what it can touch, and nothing about the model that proposed it. The isolation ladder (plain child process → container → syscall-level sandbox → microVM) is a strength/cost trade, not a safety prompt: [[Sandbox as an Execution Boundary]].
- **The executor seam** — one place where the words "run this command" become a running process, holding a backend behind a stable interface, so the mode can be swapped under a running turn without the agent noticing: [[Executor Seam & Backend Swap]]. The `exec` interface itself is declared by a Protocol, not a base class: [[Protocol (structural typing)]].
- **Authority vs execution** — *whether* a call may run is the permission resolver's decision ([[Permission Resolver (deferred decision)]]); *how* it runs is the executor's. Fusing them is how a harness ends up with a "sandbox" that is really a policy.

One consequence for this page's table: stage 3 (Validate) and stage 4 (Execute) are **different kinds of gate**. Validation is a schema check on text and guarantees legality only; execution is where legality becomes consequence. A well-formed `GmailSendEmail` call is exactly the case that passes every check before stage 4 — the exfiltration channel in [[Agent Attack Surface (fragmentary, 2026-12-10)]].

## ToolFormer: the model learning the anatomy itself

The learner's ToolFormer note (p. 8):

> "ToolFormer: LLMs can teach themselves to use tools. It trains them to decide when APIs to call, when to call them, what args to pass, and how to best incorporate the results. Before we would teach the model how and [when] this [last clause partially legible]."

- The claim is about **self-supervision**: the four decisions above stop being prompt-engineering and become learned behaviour, and the labels are generated rather than hand-written.
- The standard mechanism (external detail, not in the notes): sample candidate API calls inside text, keep only those whose insertion *reduces the model's loss on the following tokens*, then fine-tune on the kept set. That filter is why the "when" is learnable — a call is kept only if it actually helped predict what came next.
- The contrast the note draws with the old way is the important half: previously the *harness* decided when to call and what to pass; here the model is trained to decide. It is the same shift as **workflow → agent** in [[Workflow vs Agent vs Compound AI System]].

## Failure regime

- **One tool, fixed arguments:** if the call is predetermined by the task, tool use adds a decision surface for nothing — a plain function call is more reliable.
- **Selection under a large route:** many overlapping tools turn stage 1 into a retrieval problem, and the failure looks like "the agent did the wrong thing" rather than "the router picked wrong".
- **Actions with real side effects** (payments, deletes, sends): here validation is not enough, because a well-formed destructive call passes every schema check. This is where the reliability metrics in [[Capability-Reliability Gap]] stop being academic.
- **Unbounded result injection:** a tool that returns 10k tokens crowds out the instruction — the context problem the lecture lists as a core challenge of building agents.

## From the learner's notes (verbatim, 2026-12-10)

> - "Tool Use: Anatomy of a call: Select (which tool from schema in route?) → Arguments (typed fields filled for the task) → Validate (schema check, confirmed decoding) → Execute (sandboxed, result returned to context)"
> - "ToolFormer: LLMs can teach themselves to use tools. It trains them to decide when APIs to call, when to call them, what args to pass, and how to best incorporate the results."

## Sources

- `raw/sources/2026-12-10 - handwritten-notes - aposd-ch1-transformers-llm-agent-builders.md`, p. 6 and p. 8. The ToolFormer mechanism (sample → filter by loss reduction → fine-tune) is standard external detail and is labelled as such; the last ToolFormer sentence is flagged in the source note as partially legible.
