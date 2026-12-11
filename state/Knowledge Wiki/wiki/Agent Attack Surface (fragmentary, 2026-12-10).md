<!-- provenance: status=unverified (fragmentary transcription — page 5 is largely illegible) | source=raw/sources/2026-12-10 - handwritten-notes - aposd-ch1-transformers-llm-agent-builders.md (p. 5 fragments + p. 6 closing bullet) | verified-by=— | date=2026-12-10 -->
# Agent Attack Surface (fragmentary, 2026-12-10)

⚠️ **Fragment page, deliberately thin.** Page 5 of the 2026-12-10 notebook is largely illegible. What follows is the legible residue, quoted as transcribed with the uncertainty markers intact. **No claim on this page is verified, and none of it entered the knowledge graph.** It exists so the material is not lost and so the gap is visible. The learner should supply the source article (or a re-read of the page) to enrich it.

## What the fragments say

Page 5, as transcribed:

> "[Header mostly illegible; something like an article reference about adversarial agents / agent attacks]"
>
> "Adversarial attacks: e.g. [popups/prompts?] ... manipulate ... loaded to agents failing to complete their assigned tasks [~71%?] of the time, due to [illegible cause]"
>
> "Privacy & security concerns, [malicious? illegible] and typosquatting"

Page 6's closing bullet is legible and belongs to the same risk family:

> "Lack of collaboration awareness and overstepping agency"

## What can be said, and what cannot

- **Sayable:** the notebook records that adversarial manipulation of an agent's inputs was a topic of the lecture; that a failure rate in the region of 71% appears in the notes (marked uncertain); that **privacy** and **security** were named, with **typosquatting** as a concrete example; and that "overstepping agency" — an agent exceeding its assigned scope — was listed.
- **NOT sayable from this source:** what the 71% measures (share of tasks? of agents? under what attack?), what the attack vector was, whether the number is from the lecture or from a cited paper, or what the mitigations were. The conditional clause ("due to …") is illegible, and that clause is the substantive part — a failure rate without its cause is a headline.
- **Do not propagate the 71%.** It is a partially legible figure with no attached unit or source. Treat it as a flag that a number exists, not as a number.

## The connections that are safe

- **Typosquatting is a supply-chain attack on the tool layer.** An agent that selects tools by name from a route can be pointed at a near-identical, malicious package or endpoint — which is why selection quality ([[Tool Use — Anatomy of a Call]], stage 1) is a security property, not a UX one.
- **Retrieved and returned text is untrusted input.** Anything inserted into the prompt from outside — a retrieved chunk in [[RAG as a Workflow]], a tool result at stage 4 — is data the model cannot structurally distinguish from instructions. Prompt injection arrives through exactly this door.
- **"Overstepping agency" is a scope question, not an accuracy question.** It is the safety half of the task-scope challenge in [[Capability-Reliability Gap]], and it is what makes the sandbox in [[Tool Use — Anatomy of a Call]] the real boundary.

## Open questions (for enrichment)

- [ ] What attack was measured, and against what harness? The lecture's own frame — **Harness Audit Bench** scoring harness safety below task completion — suggests the 71% is a *harness* number, not a model number.
- [ ] Does "privacy" mean data exfiltration through tool calls, or memorisation/leakage from context?
- [ ] Was the failure rate per-task or per-session, and over what horizon? A per-step rate and an end-to-end rate differ by orders of magnitude once errors compound.

## Sources

- `raw/sources/2026-12-10 - handwritten-notes - aposd-ch1-transformers-llm-agent-builders.md`, p. 5 (fragments) and p. 6 (final bullet). Transcription by the ingest from photographed pages 2026-12-10; page 5's header and cause-clause are illegible in the photograph.
