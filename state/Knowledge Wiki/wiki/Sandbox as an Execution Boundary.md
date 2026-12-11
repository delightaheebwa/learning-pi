<!-- provenance: status=synthesis | source=raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md (5 Dec page, dated 2026-12-05; reviewed 2026-12-06) | verified-by=— | date=2026-12-06 -->
# Sandbox as an Execution Boundary

**Insight:** a sandbox changes **where a command runs and what it can touch** — and nothing about the model. It is an execution boundary, so the isolation ladder (process → container → syscall sandbox → microVM) is a cost/strength trade behind one seam, not a change to the agent.

## The claim

*"A step from a raw shell to a sandbox. A sandbox is an execution boundary: the working tree is the only thing it had `[?]`; only where the commands actually run changes. Nothing about the predictor changes."*

Three parts, in the notebook's order:

- **It is an execution boundary.** The subject is the process, not the policy or the prompt.
- **Only *where* changes.** Same command, same arguments, same result type — a different machine, container, or VM underneath.
- **Nothing about the predictor changes.** The model that proposed the command is untouched by the choice; a sandbox is not a safety-trained model and cannot be replaced by one.

The `[?]` flags an incomplete clause — "the working tree is the only thing it had" — presumably "had access to". It is kept as written.

## The isolation ladder

*"There is an isolation ladder → a plain child process, then a container, then a syscall-level sandbox, then a microVM. But there is one executor seam with three modes. Callers never `[change?]`."*

- **Plain child process** — cheapest; isolation is basically "a different process", filesystem and network shared.
- **Container** — image-level isolation: its own filesystem, its own network namespace, a defined mount set.
- **Syscall-level sandbox** — filters the calls the process may make (e.g. seccomp-style restrictions), which is finer than a container namespace but more configuration.
- **microVM** — a separate kernel: strongest isolation, highest start cost.

The strength axis and the cost axis rise together, and — the part that makes the ladder usable — **the choice sits behind one seam**: *"one executor seam with three modes. Callers never `[change?]`."* See [[Executor Seam & Backend Swap]] for the seam itself, and [[Testable Seam]] for the general property being used.

## The seam

*"Seam = one small swap point where you can change behaviour without touching everything that calls it."*

Applying the definition here: the executor is the single place where "run this command" becomes a running process, so the isolation level is a property of the executor's backend rather than of every call site.

## Failure regime

- **Prompt-level "safety".** Asking the model to be careful changes the predictor, which is exactly what the note says the sandbox does not do. A model cannot be the boundary its own commands run inside.
- **A container that mounts the workspace read-write.** The boundary is nominal: the process has the same files with the same rights, only a different PID namespace.
- **A sandbox with network left open.** Exfiltration needs one outbound call; isolation that permits it bounds nothing that matters (see [[Agent Attack Surface (fragmentary, 2026-12-10)]]).
- **Per-mode call sites.** If each mode is threaded through the callers, adding the fourth rung costs a refactor of everything — the ladder is no longer a ladder.
- **Assuming a child process is a sandbox.** It is the rung with the least isolation and the most surprising failures (shared env, shared cwd, shared credentials).

## My understanding

> **status=learner-note.** Verbatim notebook lines (5 Dec page), `[?]` kept.

- "A step from a raw shell to a sandbox. A sandbox is an execution boundary: the working tree is the only thing it had `[?]`; only where the commands actually run changes. Nothing about the predictor changes."
- "There is an isolation ladder → a plain child process, then a container, then a syscall-level sandbox, then a microVM. But there is one executor seam with three modes. Callers never `[change?]`."
- "Seam = one small swap point where you can change behaviour without touching everything that calls it."

**Source framing:** the ladder has four rungs but the note says **three modes** — the discrepancy is the learner's and is kept, not reconciled (a three-mode executor over a four-rung ladder is one plausible reading: the modes are off/container/hosted). The failure list is synthesis.

## Sources

- `raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md`, p. 5 ("5th December 2026"), reviewed 2026-12-06.
