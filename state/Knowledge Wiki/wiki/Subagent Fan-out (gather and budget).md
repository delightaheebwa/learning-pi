<!-- provenance: status=synthesis | source=raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md (10 Dec page + continuation, dated 2026-12-10; reviewed 2026-12-11) | verified-by=— | date=2026-12-11 -->
# Subagent Fan-out (gather and budget)

**Insight:** fan-out is a **context-engineering move with a hard budget** — each child runs in its own window, `asyncio.gather` runs them concurrently, and a semaphore, a prompt cap, and a per-child byte allowance decide what the parent can afford to hear back.

## What a subagent is

*"Subagents are context engineering + YAML frontmatter; e.g. Markdown plus YAML frontmatter."*

Two ingredients, both already in the notebook:

- **Context engineering** — the child's value is that it has its *own* window: it can read twenty files without any of them entering the parent's context, and it returns a report instead ([[Context Engineering (four components)]]).
- **YAML frontmatter** — the child's identity, description, and `allowed-tools` are metadata at the top of a Markdown file ([[YAML Frontmatter & the allowed-tools Gate]]). The file *is* the agent: prose instructions plus declared authority.

The examples the notebook records are deliberately narrow:

- *"Personas are limited to git commands"* — one persona whose allow-list is a single CLI surface.
- *"explorer is read-only and cannot recurse or ask"* — three restrictions at once: no writes, no spawning further children, no questions back to the user. Read-only *and* non-recursive *and* non-interactive is what makes an explorer cheap and predictable.

## Gather

*"Fan-out uses asyncio.gather."* / *"The scouts work at once and their reports are collected together — asyncio.gather runs coroutines concurrently."*

`gather` is the concurrency primitive, not the budget: it starts all coroutines and returns their results as a list, in submission order. Ordering is preserved even though completion is not — which is why the parent can map report *i* to prompt *i*.

## The budget

*"Under a semaphore of four, at most 6 prompts, a per-child report cap derived from roughly 16000 bytes, retry-once, and a gather+report footer."*

- **Semaphore of four** — at most four children in flight; the rest queue ([[Semaphore (concurrency limiter)]]).
- **At most 6 prompts** — an *absolute* cap, independent of the semaphore. Four in flight, six total: the second number is the cost ceiling.
- **Per-child report cap = ~16000 bytes ÷ n** — *"The shared 16000 byte budget is divided by the number of prompts, giving a per-child cap."* The parent's appetite for reports is fixed; each child's allotment shrinks as siblings are added, which forces the fan-out width to be a real decision.
- **Retry-once** — a single retry for a failed child: enough to survive a transient error, not enough to hide a systematically broken prompt.
- **Gather + report footer** — the collected reports are assembled under a common footer, so the parent receives one structured artifact rather than n loose messages.

The two caps in series are the interesting design: the semaphore bounds *simultaneity*, the prompt cap bounds *total work*, and the byte budget bounds *what comes back*. Without the third, four children can each return a transcript that reconstructs the context the fan-out was meant to avoid.

## Failure regime

- **Unbounded fan-out.** `gather` over every candidate without a semaphore: provider rate limits, plus n simultaneous readers of the same files.
- **A report budget that ignores n.** A fixed 16 000 bytes per child turns a wide fan-out into a context flood; the division is what keeps the total constant.
- **A child that can recurse.** Depth is unbounded, and the cost is invisible until it explodes — hence the explorer's explicit "cannot recurse".
- **A child that can ask.** A blocking question from a background worker stalls the whole fan-out; the "cannot ask" restriction is what keeps children interruptible only at the parent.
- **Retry without a cap.** Retrying a broken prompt converts one failure into a loop.
- **A read-only child asked to fix.** The instructions and the allow-list disagree; the child reports success and changes nothing.

## My understanding

> **status=learner-note.** Verbatim notebook lines (10 Dec page and its continuation).

- "Subagents are context engineering + YAML frontmatter; e.g. Markdown plus YAML frontmatter."
- "Personas are limited to git commands; explorer is read-only and cannot recurse or ask. Fan-out uses asyncio.gather."
- "Under a semaphore of four, at most 6 prompts, a per-child report cap derived from roughly 16000 bytes, retry-once, and a gather+report footer."
- "The shared 16000 byte budget is divided by the number of prompts, giving a per-child cap. `[16000 ÷ n?]`"
- "The scouts work at once and their reports are collected together — asyncio.gather runs coroutines concurrently."

**Source framing:** `[16000 ÷ n?]` is the learner's own uncertain restatement and is kept. The "two caps in series" reading and the failure list are synthesis.

## Sources

- `raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md`, the "10th December 2026" page and its continuation (single flight / fan-out budget), reviewed 2026-12-11.
