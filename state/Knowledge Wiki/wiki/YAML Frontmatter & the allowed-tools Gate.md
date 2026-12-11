<!-- provenance: status=synthesis | source=raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md (p. 3, dated 2026-12-03; reviewed 2026-12-04) | verified-by=— | date=2026-12-04 -->
# YAML Frontmatter & the allowed-tools Gate

**Insight:** the `---` block at the top of a skill or agent file is **data read before the prose**, and one of its keys — `allowed-tools` — is a list the gate checks *before* anything runs. It is a permission surface written as metadata.

## The frontmatter

- *"The two dashed lines wrap the frontmatter on a skill file"* and *"YAML frontmatter is what is between the `---` delimiters."*
- The same page repeats the line with a different referent — *"The two dashed lines wrap the settings block at the top of the file"* — so the note carries both readings: on a **skill/agent file** it wraps frontmatter; on a **settings file** the block is configuration. Both were transcribed; the notebook does not reconcile them.

## `allowed-tools`

*"allowed-tools is a list of strings the gate checks before running."*

- It is **a list**, not a sentence: the gate needs a machine-readable set.
- It is **checked**, which is the only reason it is worth writing. A list with no enforcement point is documentation that reads like a control.
- It **narrows** the agent's action space per file: a persona can be limited to git commands, an explorer to reads (see [[Subagent Fan-out (gather and budget)]]).

This is the same authority question as [[Tool Use — Anatomy of a Call]] and [[Agent Attack Surface (fragmentary, 2026-12-10)]]: what an agent may do is a property of its configuration, not of its prompt's tone.

## Failure regime

- **A gate that never reads it.** The frontmatter says `allowed-tools: [Read]` and the runner passes everything through — the control is decorative, and worse than none because it is believed.
- **Malformed YAML.** An unquoted value containing a colon splits into a mapping, the key is dropped, and the gate sees an empty allow-list (fail-open) or a parse error at load (fail-closed). Which one you get is a choice; it should be made explicitly.
- **An allow-list wider than the task.** `allowed-tools: [Bash]` in a file that only needs `git status` grants a shell. The list should be the smallest set the file's instructions actually use.
- **Two sources of truth.** Tools listed in the prose *and* in the frontmatter disagree; nothing compares them.

## My understanding

> **status=learner-note.** Verbatim notebook lines (3 Dec continuation page).

- "The two dashed lines wrap the frontmatter on a skill file"
- "The two dashed lines wrap the settings block at the top of the file. YAML frontmatter is what is between the `---` delimiters."
- "allowed-tools is a list of strings the gate checks before running"

**Source framing:** the duplicated delimiter line is in the original; the two referents (a skill file vs a settings block) are both kept rather than resolved. The "fail-open vs fail-closed" point is synthesis — the notebook does not discuss malformed frontmatter.

## Sources

- `raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md`, p. 3 (the "Sketch the harness" continuation), reviewed 2026-12-04.
