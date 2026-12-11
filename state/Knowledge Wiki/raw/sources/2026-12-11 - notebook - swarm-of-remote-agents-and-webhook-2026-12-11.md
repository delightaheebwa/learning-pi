# Raw source — handwritten notebook, two pages dated 11th December 2026 (swarm of remote agents, webhook, `asyncio.run`)

Transcribed 2026-12-11 from two photographed pages the learner supplied in the main session (WhatsApp batch 2026-12-11 15.08.50). The photos themselves are not copied into `raw/assets/` — the learner attached them to the session, and this note is the transcription of record. Transcription is verbatim with light cleanup only: a `[bracketed]` expansion spells out an uncertain or abbreviated reading and **no** wording, order, or emphasis was changed. Uncertain readings are flagged `[?]`, and every flag is carried unchanged into the wiki pages.

**Nothing on these pages comes from a fetched source.** Both pages are the learner's own handwriting about agent-harness material already in the notebook series. No document, slide deck, or URL was attached with them, and no claim on either page is attributed here to an outside text.

---

## Page 1 — (`WhatsApp Image 2026-12-11 at 15.08.50 (1).jpeg`)

> **Excluded from extraction — crossed-out pencil line at the top of the page.** Mostly illegible; visible fragments only: *"From …"*, *"create … configure your …"*, *"the two that our agent was made able to …"*, *"the co …"*, *"using the agent — it isn't us"*. The line is struck through, and it was **not** extracted into any wiki page or graph record.

- If reviving `[? likely: rerunning]` some builder + dependency bug (as it depends) across different environment `[environments]`, our agents' care logs `[? likely: core logs]` won't care who is calling it.

- Webhook: A URL another service can call to start a job for you.

## Page 2 — (`WhatsApp Image 2026-12-11 at 15.08.50.jpeg`)

11th December 2026

Swarm of remote agents. Here we have no intake `[? possibly: interactive]` screen and no stream parser. We can just give it a prompt, let it execute a task, and receive the result. Hence a swarm can run an agent without us sitting in front of the computer.

asyncio.run() enables us to run kernel `[? possibly: normal]` Python code to execute asynchronous function agent.run(). In asyncio.run(agent.run(...)) creates a coroutine, `[agent.run()]` starts an event loop `[?]`. The event loop executes the coroutine. It waits for the coroutine to finish. It returns the result (if there is one) and closes the event loop.

Q: When running remote agents in parallel, each agent gets its own container which `[?]` and section `[? possibly: separate]` branch.

---

## What was taken, what was held

- **Extracted (4 concepts):** the webhook definition (page 1) · the swarm-of-remote-agents claim (page 2) · the `asyncio.run` / event-loop lifecycle (page 2) · the parallel-isolation **question** (page 2, posed by the learner as a question and kept as one).
- **Held, not extracted:** page 1's first bullet. Three separate readings in it are uncertain — `reviving` vs `rerunning`, `care logs` vs `core logs`, and the referent of "builder + dependency bug" — and the sentence, read any of the three ways, asserts something the page does not make checkable. It is preserved above and nowhere else.
- **Excluded:** the crossed-out pencil line, which the learner struck through.
