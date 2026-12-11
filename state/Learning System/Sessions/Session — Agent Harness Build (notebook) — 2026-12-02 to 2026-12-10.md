# SESSION: Agent harness build — handwritten notebook, 2–10 Dec (backdated ingest) — 2026-12-02 → 2026-12-10

> **Purpose:** Capture what happened in this learning session. The assistant uses this to update the Knowledge Base at the end of the session.

## Session Info

- **Dates (as written on the notes):** **2026-12-02 · 2026-12-03 · 2026-12-04 · 2026-12-05 · 2026-12-08 (assigned by continuity) · 2026-12-09 · 2026-12-10**
- **Ingested:** 2026-12-11 (single consolidated backdated ingest, at the learner's request: *ingest as if the notes were ingested on the dates written, and as if each date's material was reviewed the next day*)
- **Topic:** the hands-on **build side** of the agent-harness work started with CS 329Z "LLMs for Agent Builders" Lecture 2 (ingested 2026-12-10): the Pydantic AI loop, loop verbs and steering, the permission resolver, the executor seam / sandbox, Pydantic settings and field machinery, compaction, and subagent fan-out
- **Mode:** **ingest, standalone (paper)** — no teaching loop, no interrogation, **no graded item**, so **no attempt**, **no mistake**, **no dependency event**, and **no consolidation rung** (nothing was ghost-written into `## My understanding`)
- **Source:** `Knowledge Wiki/raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md` — verbatim transcription of **10 handwritten pages**, with uncertain readings flagged `[?]` and illegible runs `[illegible]`, all carried into the wiki unchanged
- **New Concepts Introduced:** 24 (below)
- **Concepts Enriched:** `Tool Use — Anatomy of a Call` (stage 4 "Execute" now links to the execution-boundary / executor-seam pages; row dates unchanged — enrichment is not a review)

---

## Backdating applied (note date → review date)

| Note date | Source pages | Review date (= note date + 1, capped 2026-12-11) | `next_review` (+3d) |
|---|---|---|---|
| 2026-12-02 | pp. 1–2 ("By the 20 line Agent") | **2026-12-03** | 2026-12-06 |
| 2026-12-03 | p. 2–3 ("Sketch the harness") + the undated continuations | **2026-12-04** | 2026-12-07 |
| 2026-12-04 | p. 4 + awaitable-mechanics continuation | **2026-12-05** | 2026-12-08 |
| 2026-12-05 | p. 5 (raw shell → sandbox) | **2026-12-06** | 2026-12-09 |
| 2026-12-08 *(assigned by continuity)* | undated page between 5 Dec and 9 Dec | **2026-12-09** | 2026-12-12 |
| 2026-12-09 | "Context Engineering" + its continuation | **2026-12-10** | 2026-12-13 |
| 2026-12-10 | "10th December 2026" + single-flight continuation | **2026-12-11** | 2026-12-14 |

**No row is stamped 2026-12-11 unless its material is from the 2026-12-10 group.** Two concepts span two groups and take the **later** review date: `Compaction Boundary (tool-call pairing)` (introduced 3 Dec, escalated 9 Dec → 2026-12-10) and `object.__setattr__ (frozen-object bypass)` (3 Dec · 9 Dec · 10 Dec → 2026-12-11). Attempts are **empty** for every row (`attempts: []`, `interval_index` 0): mastery is **unknown, not zero**.

**The 2026-12-08 group is assigned, not dated.** One notebook page carries no date header. It begins mid-sentence ("change."), continues the 5 Dec page, and is continued by the 9 Dec page's top half — so it is grouped as **assigned-by-continuity 2026-12-08**, and every page and row sourced from it says so.

---

## What was ingested, by group

### 2026-12-02 — the 20-line core (3 new concepts)

`The 20-Line Agent Core` · `Event & Tagged Union (harness events)` · `Slots (fixed field storage)` · `Type Hints Are Not Enforced at Runtime`.

Pydantic AI as the loop we do not rewrite; `async with` managed run; `async for node in run` stepping the graph; the model-request step; **Boundary = safe pause point**; events as tiny immutable notes in a tagged union (`|` builds the union); harness owns the loop, model proposes the next action; everything agent-like is glue. Slots fix a class's fields; the Python runtime does not enforce type hints, though tooling can read them and halt.

### 2026-12-03 — sketch the harness, Pydantic's first deep dive (7 new concepts)

`pyproject.toml, Console Scripts & Click Entry Points` · `YAML Frontmatter & the allowed-tools Gate` · `Progressive Disclosure (skills tiers)` · `BaseSettings (env-backed settings)` · `Compaction Boundary (tool-call pairing)` · `Semaphore (concurrency limiter)` · `object.__setattr__ (frozen-object bypass)`.

TOML section headers, `[project.scripts]` → `package.module:function`, click's group/command/option triple, and the fresh-clone sequence ending in an **evaluation check**. Skills as three tiers of progressive disclosure; AGENTS.md under 300 lines (Anthropic guidance, figure flagged); `BaseSettings` + `SettingsConfigDict` (extra keys, aliasing, typed validation), `SecretStr`, `Literal`, `model_fields_set`; the **compaction boundary** (keeps a tool call with its result; halfway split then boundary-respecting logic) with **micro** vs **full** compaction; `Semaphore` as a job counter; `object.__setattr__` on frozen models.

### 2026-12-04 — loop verbs and async types (5 new concepts)

`Loop Verbs (Steer, Allow, Abort)` · `Async Generator as a Two-Way Channel` · `Awaitable Chain (call, coroutine, await, result)` · `Permission Resolver (deferred decision)` · `Domain Entity vs Pydantic Model`.

Three input verbs scheduled at the next safe boundary; the permission gate's allow/ask/deny; the async generator that hands out *and* receives (how steering reaches a paused loop); the awaitable chain `call → coroutine → await → result`; `Callable[[PermissionRequest], Awaitable[PermissionDecision]]` and why a plain function call cannot wait for a human — the call is deferred, checked, and returns to the model as text through `ModelReply`; domain entity vs Pydantic model, with the permission request as a **frozen, slotted dataclass, not a Pydantic model**.

### 2026-12-05 — the sandbox (1 new concept)

`Sandbox as an Execution Boundary`. Only *where* commands run changes; nothing about the predictor changes; the isolation ladder (child process → container → syscall sandbox → microVM) behind **one executor seam with three modes** (the four-rung/three-mode discrepancy is the learner's and is kept, not reconciled); `Seam = one small swap point`.

### 2026-12-08 *(assigned by continuity)* — contracts and channels (2 new concepts)

`Protocol (structural typing)` · `asyncio.Queue (typed mid-turn channel)`.

`Protocol` = required methods, no base class; **inheritance for shared implementation, Protocol for a shared interface**; `class SandboxBackend(Protocol)` and "an object fits if it has the required methods". `asyncio.Queue[str]` is an annotation, `asyncio.Queue()` an instance; `await get()` waits instead of failing, and `await` appends the instruction rather than the coroutine.

### 2026-12-09 — context engineering + executor seam (2 new concepts, 2 enrichments)

`Context Engineering (four components)` · `default_factory (fresh mutable defaults)`; enriched `Compaction Boundary (tool-call pairing)` and `Executor Seam & Backend Swap`.

Four components (context window, memory, skills, LSP); first threshold → micro-compaction, second → full compaction with a condensed prefix + recent tail. Two loader filenames (`AGENTS_FILENAME`, `MISSION_FILENAME`) as module constants; `files.py` finds memory files vs `settings.py` configures limits. `Field(default_factory=list)` vs the shared `tools = []`; `Validator` runs after loading; `object.__setattr__` bypasses a frozen object's normal assignment.

### 2026-12-10 — subagent fan-out (2 new concepts, 2 enrichments)

`Subagent Fan-out (gather and budget)` · `Single Flight (in-flight dedupe)`.

Subagents = context engineering + YAML frontmatter; personas limited to git commands, explorer read-only / non-recursive / non-asking; `asyncio.gather` for concurrency; the budget — semaphore of four, at most 6 prompts, per-child report cap = ~16 000 bytes ÷ n, retry-once, gather+report footer. **Single flight** collapses duplicate in-flight work. `object.__setattr__(self, "allow_rules", self.parse_rules(self.allow))` derives the permission rules at construction.

---

## What the ingest deliberately did not do

- **No attempts, no Mistakes rows, no dependency events.** Nothing was asked and nothing was graded, so there is no evidence to grade and no miss to classify. Every row's `Attempts.json` entry is a **stub** (`attempts: []`, `interval_index` 0, `feynman` null) — mastery is *unknown*, never zero.
- **No `## My understanding` ghost-writing.** The pages carry the learner's **verbatim notebook lines** under `## My understanding`, marked `status=learner-note`, with `Source framing:` lines around them. No consolidation rung ran, so nothing was paraphrased, polished, or invented; the learner's own strikethrough corrections (`~~non-event/api~~`, `~~flexible dictionaries → slot~~`) are preserved.
- **No `[?]` or `[illegible]` resolved.** Every flag in the transcription is reproduced on the page it came from. Two of the learner's own noted uncertainties are kept as open questions rather than smoothed (`pops [the pipe?]`, `LocalExecutor` described both as "do-nothing stub" and as "really runs commands").
- **No position pointer moved.** Phase 1 L10 (Checkpoint 6/6, mini 1/3, Hidden Piece 2 Part 2) is untouched, and the Structured Outputs branch resume (A+1n) is untouched. `MISSION.md`, `CURRICULUM.md`, and `💡 Learning Profile.md` were **not** edited — this is an off-curriculum paper ingest.

## Open questions carried forward

- `pops [the pipe?]` — what the abort verb drains is not legible on the page.
- Four isolation rungs vs **three executor modes** — which mode is missing, or whether two rungs share one mode, is not stated.
- `LocalExecutor`: "a do-nothing stub" and "really runs commands on the host in 'none' mode" are two descriptions in one line; which object each belongs to is unresolved.
- The p. 3 duplicate "two dashed lines" line names two different referents (a skill file's frontmatter, a settings block).
- `[16000 ÷ n?]` — the per-child report cap's exact arithmetic and rounding are the learner's uncertain restatement.
- The AGENTS.md line-count guidance (300 / "guard around 600" / 200) — only 300 is attributed; the others' referents are in an illegible run.

## State

- **24 new Active Concepts rows** in a new off-curriculum section, all `aiefs`, `developing`, `attempts: []`, `Last Q Type` `definitional`, each dated to **its group's review date** (not to 2026-12-11).
- **24 new wiki pages** + `index.md` (1 Sources line, 24 Concept lines) + `log.md`; **1 page enriched** (`Tool Use — Anatomy of a Call`).
- **Raw source:** one immutable transcription, already on disk, unchanged by this ingest.
