<!-- provenance: status=synthesis | source=raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md (undated page assigned 2026-12-08 + 9 Dec page; reviewed 2026-12-10) | verified-by=— | date=2026-12-10 -->
# Executor Seam & Backend Swap

**Insight:** the **Executor is the one place where "run this command" becomes a running process**, and it holds a backend behind a stable interface — so the sandbox mode can change mid-turn without the agent, or the code that calls it, noticing.

## The seam

- *"Executor is the single place where the words 'run this command' actually turn into a running process."* One translation point from text to effect: everything upstream deals in command strings, everything downstream deals in processes.
- *"Sandbox Executor drives one backend and reuses it across the session. The class wraps the backend behind a stable run seam. The user agent doesn't need to change when you replace the underlying backend, provided the executor's interface remains the same. SandboxExecutor is an intermediary."*
- The payoff is stated as a capability, not a theory: *"You can swap the backend under a running turn and watch the downgrade move without the agent noticing."*

That last line is the test of the seam. If the agent has to be told which mode it is in, the seam leaks; if the transcript changes shape when the mode changes, the swap was not invisible.

The pieces the notebook names around it: *"the execution contracts, the container and hosted backends, the workspace mapper, and the executor and bash tools."* The **workspace mapper** is what makes two backends equivalent — it decides which host directory appears as the working tree inside each environment.

## Two backends, two execution models

- **`LocalExecutor`** — *"really runs commands on the host in 'none' mode"*. No isolation: the mode is a *name* for the absence of one, not a stub.
- **Container / hosted backends** — *"docker exec starts a fresh process in a container for each call. Simpler execution model."* Fresh per call means no shell state carried between calls (no `cd`, no exported variables, no background jobs); each command must be self-contained.
- **`SandboxExecutor`** — the intermediary that owns one backend instance for the session, so a container can be reused across calls even though each `exec` is a fresh process.

## The Null Object pattern

*"A Null Object is an object that provides the expected interface when normal functionality is unavailable. Instead of returning None when querying the executor, you get an error. Nope, None doesn't have a run() method `[?]`. You provide an object that implements the expected interface."*

The notebook's own self-correction is the clearest statement of the pattern:

- returning `None` for "no executor" makes every caller write `if executor is not None`, and the one that forgets gets `AttributeError: 'NoneType' object has no attribute 'run'`;
- returning a **Null Object** — an executor whose methods exist and do nothing (or raise deliberately) — keeps the caller's code shape identical;
- the danger moves: a Null Object that *silently succeeds* hides the missing capability. The honest version fails loudly from inside a well-typed interface.

## Failure regime

- **Constructing the backend per call.** Correct isolation, no reuse: every command pays container start-up and loses the session-scoped state the executor existed to keep.
- **Leaking backend detail into the prompt.** Telling the model it is "in docker" makes behaviour depend on the mode; the swap is then visible and the seam is decorative.
- **Assuming shell state persists.** With `docker exec`, `cd /app` in one call has no effect on the next — a classic silent failure where the command runs in the wrong directory.
- **A Null Object that passes.** A no-op executor that returns success makes "sandboxing is off" indistinguishable from "the command worked".
- **The executor as a second permission gate.** It decides *how* to run, not *whether* to; authority belongs to the resolver ([[Permission Resolver (deferred decision)]]), and isolation to the backend.
- **Two seams.** If the bash tool also spawns processes, the executor is no longer the single translation point and the isolation level can be bypassed.

## My understanding

> **status=learner-note.** Verbatim notebook lines (undated page assigned 2026-12-08, plus the 9 Dec top half), in order.

- "Executor is the single place where the words 'run this command' actually turn into a running process."
- "The pieces that matter are the execution contracts, the container and hosted backends, the workspace mapper, and the executor and bash tools. You can swap the backend under a running turn and watch the downgrade move without the agent noticing."
- "Sandbox Executor drives one backend and reuses it across the session. The class wraps the backend behind a stable run seam. The user agent doesn't need to change when you replace the underlying backend, provided the executor's interface remains the same. SandboxExecutor is an intermediary."
- "LocalExecutor really runs commands on the host in 'none' mode; it's a do-nothing stub. Host executor will return an ExecResult `[?]`. A Null Object is an object that provides the expected interface when normal functionality is unavailable. Instead of returning None when querying the executor, you get an error. Nope, None doesn't have a run() method `[?]`. You provide an object that implements the expected interface."
- "docker exec starts a fresh process in a container for each call. Simpler execution model."

**Source framing:** the notebook calls `LocalExecutor` both "a do-nothing stub" and "really runs commands on the host" — two different objects' descriptions run together in the transcription; both readings are kept. The `[?]` markers are the transcription's. The "test of the seam" sentence and the failure list are synthesis.

## Sources

- `raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md`, the undated page assigned **2026-12-08** by continuity and the 9 Dec page's top half (which continues it), reviewed 2026-12-10. Contract definition: [[Protocol (structural typing)]]. Boundary rationale: [[Sandbox as an Execution Boundary]].
