<!-- provenance: status=synthesis | source=raw/sources/2026-12-11 - notebook - swarm-of-remote-agents-and-webhook-2026-12-11.md (page 1, dated 11th December 2026) | verified-by=— | date=2026-12-11 -->
# Webhook (inbound trigger URL)

**Insight:** a webhook is the direction of a call reversed — the URL you hand out is one another service calls **into you**, so the thing that starts the work is an inbound request rather than your own loop.

## The definition

*"Webhook: A URL another service can call to start a job for you."*

Three parts of that sentence are load-bearing:

- **A URL** — the endpoint is the contract. It has to exist, be reachable, and stay stable; changing it silently breaks every sender that was configured with the old one.
- **Another service can call** — the caller is a machine, not a person, and it calls on an **event** (a payment settled, a file pushed, a build finished). Pulling on a schedule becomes pushing on occurrence, so latency is bounded by the sender rather than by your poll interval.
- **To start a job** — the request starts work; it does not carry the work's result. The sender gets an acknowledgement, and the outcome goes somewhere else (a job store, a status endpoint, or a second callback).

## What the inversion costs

Because the call arrives unannounced and from outside, four properties stop being free (this section is standard practice, not the notebook's words — it is labelled synthesis on this page):

- **Authenticity.** Anyone who learns the URL can start the job. The usual answer is a shared-secret signature over the raw body, verified before the body is parsed — which is the same seam as [[Sandbox as an Execution Boundary]] in miniature: the boundary is checked at the entry, not inside the work.
- **Idempotency.** Delivery is at-least-once in practice: senders retry on timeouts and non-2xx replies, and some retry on success too. Without a delivery id recorded once, a retry is a second job — and for a job with side effects that is a duplicate charge, not a duplicate log line.
- **Time.** The request has a deadline and the job does not. Doing the work inside the request means the sender's timeout fires while the job is half done, and the sender's retry re-enters the same half-done state.
- **A return path.** With no session to return through, the result needs a place to land — poll a status URL, or call a second webhook back. A webhook with no return path is a job you can start and cannot collect.

## Nearest neighbours

- **Polling** — you ask; the same information, opposite ownership of the clock. Polling costs an idle query per interval; a webhook costs a public endpoint that must stay up.
- **A schedule (cron)** — the trigger is time, and the work is the same shape every time; a webhook's trigger is an event, so the payload is part of the input.
- **A tool call the agent makes** — the agent initiates and gets the answer back in its own loop ([[Tool Use — Anatomy of a Call]]). A webhook is how the outside world initiates against an agent that is *not* running.

## Failure regime

- **No signature check** (or a check after parsing): anyone with the URL starts jobs — cost, and a foothold.
- **No delivery-id dedupe:** retries multiply the job; a fan-out of duplicates against something that charges money.
- **The work done inside the request:** the sender times out, retries, and the job runs twice while the first copy is still writing.
- **Assuming exactly-once:** nothing in HTTP delivers it; only the receiver's idempotency key does.
- **The URL treated as the secret:** URLs leak through logs, proxies, and referrers, and they cannot be rotated without a coordinated change on the sender's side.
- **No return path:** the job runs and its result is unobservable — the exact failure a dashboard hides until the first audit.

## My understanding

> **status=learner-note.** Verbatim notebook line (page 1, 11th December 2026).

- "Webhook: A URL another service can call to start a job for you."

**Source framing:** the notebook states the definition only — no delivery semantics, no authentication, no return path. Everything above the definition is synthesis of the standard pattern, marked as such, and the page asserts nothing the learner did not write as if it were his.

## Sources

- `raw/sources/2026-12-11 - notebook - swarm-of-remote-agents-and-webhook-2026-12-11.md`, page 1 (the webhook definition), dated 11th December 2026.
