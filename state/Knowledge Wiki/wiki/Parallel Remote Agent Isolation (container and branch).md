<!-- provenance: status=synthesis | source=raw/sources/2026-12-11 - notebook - swarm-of-remote-agents-and-webhook-2026-12-11.md (page 2, dated 11th December 2026) | verified-by=— | date=2026-12-11 -->
# Parallel Remote Agent Isolation (container and branch)

**Insight:** the learner's **open question**, kept open — when remote agents run in parallel, each one gets its own container *and* its own branch, because parallelism turns two things that were private into contention points: the workspace the commands run in, and the git working tree the results land in.

## The question, as written

*"Q: When running remote agents in parallel, each agent gets its own container which `[?]` and section `[? possibly: separate]` branch."*

The page marks it `Q:` and leaves two readings unresolved — the word after "container which" is illegible, and `section` vs `separate` is uncertain. Both flags are carried here unchanged. **This page records the question and what the question is about; it does not claim the learner asserted an answer.**

## Why a container (the workspace is shared by default)

Two agents running commands in one filesystem are racing on the same paths. Neither has to be wrong for the result to be wrong: the second write lands on the first's half-finished state, and after that no one can say which run produced which file.

A container per agent gives each run an independent root, which buys three things at once — a failed run's mess is confined, a successful run's artifact is exportable as a unit, and the toolchain a run needs is fixed at the image rather than borrowed from whatever the host had. This is the same boundary already recorded for a single run, applied per agent: *where the commands actually run* is what changes ([[Sandbox as an Execution Boundary]], [[Executor Seam & Backend Swap]]).

**What a container does not isolate:** the remote service's rate limits, the model's budget, the git remote every branch eventually lands in, or any non-filesystem state the agents share (a database, one API account). Isolation is per-resource and has to be claimed per-resource.

## Why a branch (and the gap the notebook's phrasing hides)

Git's working tree and index are **single per checkout**, so two agents committing in one repository interleave history: one run can commit files the other had half-written, and the resulting history cannot be bisected back into two attributable runs. A branch per agent makes each run's diff one reviewable, revertable unit, and pushes the only genuinely shared step to the merge.

The gap is this: **a branch is not a workspace.** Two processes sharing one working tree cannot usefully be "on" two branches at the same time — checking one out rewrites the tree under the other. Per-agent branches therefore *require* per-agent checkouts, which is what a per-agent container with its own clone (or a `git worktree`) supplies. The container half and the branch half are one requirement, not two: the branch is meaningless without the checkout that holds it, and the checkout is what the container makes safe.

## What parallel agents then still fight over

- **The merge point.** Every branch converges on one remote; conflicts there are the new contention, and someone (or something) must own that merge.
- **Ordering.** Parallel branches give no order, so a later agent's work may be based on a state the earlier agent has already changed — the isolation that prevents clobbering also removes the serialisation that made the dependency true.
- **Budget.** n containers is n times the compute and n parallel claims on one provider's rate limit; the concurrency bound belongs to the swarm, not the container ([[Semaphore (concurrency limiter)]], [[Subagent Fan-out (gather and budget)]]).

## Failure regime

- **Shared workspace, no container.** Silent lost writes; the winner is whichever command finished last.
- **Per-agent branch on one shared working tree.** Each checkout clobbers the others; the branch list looks isolated and the filesystem is not.
- **Per-agent containers with no artifact export.** The run succeeds and dies with the container.
- **A container with the host workspace mounted read-write** — the boundary is drawn and then opened, which is the same failure a sandbox has.
- **Branches with no merge owner.** Workspace sprawl: n branches, none reviewed, and the results never land.
- **Parallelism over a shared external effect.** Two agents pushing, two agents calling the same charge API — the thing that is not isolated is exactly the thing that matters.
- **n unbounded.** Nothing above limits the count; the stream of submissions is the only throttle.

## Open question (carried, not resolved)

- What does the illegible word after *"its own container which …"* attribute to the container — the code, the environment, or the log?
- Does `section` mean *separate* branch, or a section *of* a branch? The mechanism above assumes one branch per agent; the page's wording does not settle it.

## My understanding

> **status=learner-note.** Verbatim notebook line (page 2, headed "11th December 2026"), `[?]` flags preserved. It is posed as a **question**, not a claim.

- "Q: When running remote agents in parallel, each agent gets its own container which `[?]` and section `[? possibly: separate]` branch."

**Source framing:** the notebook poses the question and stops. The reasons (workspace races, git's single index, branch-not-a-workspace) are synthesis of the standard parallel-execution problem, labelled as such; the two unresolved readings are kept as the learner's, not answered on his behalf.

## Sources

- `raw/sources/2026-12-11 - notebook - swarm-of-remote-agents-and-webhook-2026-12-11.md`, page 2 (the parallel-isolation question), dated 11th December 2026.
