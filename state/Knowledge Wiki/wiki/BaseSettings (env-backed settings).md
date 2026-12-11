<!-- provenance: status=synthesis | source=raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md (3 Dec continuation page, dated 2026-12-03; reviewed 2026-12-04) | verified-by=— | date=2026-12-04 -->
# BaseSettings (env-backed settings)

**Insight:** `BaseSettings` is a Pydantic model whose **input is the environment** — it reads env vars and `.env`, fails loudly on a missing required value, and hides secrets from logs; `SettingsConfigDict` is where you decide how forgiving that read is.

## What it is

*"BaseSettings → A Pydantic class that reads its values from environment variables and a .env file, so it manages application settings."*

The discriminator against an ordinary Pydantic model is **where the values come from**: a `BaseModel` is constructed from data you pass; a `BaseSettings` is constructed by *looking around* — process environment first, then `.env` — and validating what it finds.

## `SettingsConfigDict`

*"SettingsConfigDict configures how settings are loaded and handled — it sets how to behave."* The notebook's list of what it controls:

- **ignores extra keys** — an unknown env var does not raise.
- **field aliasing** — the env var name need not equal the field name (`API_KEY` → `api_key`).
- **model validate checks typed values** — values arrive as strings from the environment, so the type has to be applied and checked at load.

## The field authors' tools

- **`SecretStr`** — *"A string Pydantic hides when printed, so API keys do not leak into your logs."* The protection is on the *repr* path: printing settings shows `**********`, not the key.
- **`Literal`** — limits choices to a declared set, which turns a typo'd mode into a validation error rather than a silent branch.
- **`Field`** — *"A way to give a setting a default and add rules."*
- **`model_fields_set`** — *"shows what the user supplied"*, i.e. which fields came from outside rather than from defaults. That is the difference between "the default is right" and "nobody configured this".
- **`object.__setattr__`** — *"helps on frozen models"*; see [[object.__setattr__ (frozen-object bypass)]] for what it actually does and when it is legitimate.

## Failure regime

- **A default where a required value belongs.** No error at startup, a wrong endpoint in production, and the only symptom is behaviour.
- **`SecretStr` printed via `.get_secret_value()`.** The type hides the value on the repr path; unwrapping it into a log line defeats it. The secret is protected at the *printing* boundary, not at every use.
- **Extra keys silently ignored.** Convenient for shared environments, dangerous for typos: `OPENAI_KEY` is ignored, the field falls back to its default, and nothing says so. `model_fields_set` is the check that catches it.
- **Settings read late.** A settings object constructed inside a request handler turns a startup misconfiguration into a per-request failure (and usually a per-request re-read of the environment).

## My understanding

> **status=learner-note.** Verbatim notebook lines (3 Dec continuation page; the deep-dive list is the learner's own compressed sequence).

- "BaseSettings → A Pydantic class that reads its values from environment variables and a .env file, so it manages application settings; and SettingsConfigDict configures how settings are loaded and handled — it sets how to behave."
- "SettingsConfigDict ignores extra keys, field aliasing, model validate checks typed values, SecretStr hides secrets, Literal limits choices, `model_fields_set` shows what the user supplied, and `object.__setattr__` helps on frozen models."
- "SecretStr → A string Pydantic hides when printed, so API keys do not leak into your logs."
- "Field → A way to give a setting a default and add rules."

**Source framing:** the flashcard definition of `BaseSettings` is the learner's; the failure list is synthesis from the same facts (the notebook does not discuss failure modes on this page).

## Sources

- `raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md`, the undated 3 Dec continuation page ("Pydantic gets its first deep dive here"), reviewed 2026-12-04. See also [[JSON Schema Validation & Retry (Pydantic + Instructor)]] for the same library doing validation rather than configuration.
