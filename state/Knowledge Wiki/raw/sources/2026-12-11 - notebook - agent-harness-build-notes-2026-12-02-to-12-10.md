# Raw source — handwritten notebook, agent-harness build notes (2026-12-02 → 2026-12-10)

Transcribed 2026-12-11 from 10 photographed notebook pages (WhatsApp batch 2026-12-11 13.56). Transcription is verbatim with light cleanup only (spelling, `bc`→because-class abbreviations). Uncertain readings are flagged `[?]`; illegible runs are `[illegible]`. Struck-through words in the notebook are kept in `~~strikethrough~~` where legible. Pages carry no page numbers; date headers are reproduced as written. Pages without a date header are continuation pages and are grouped under the dated section they continue; the grouping is annotated.

---

## 2026-12-02 — "By the 20 line Agent" (page 1, photographed rotated)

2nd December 2026.

By the 20 line Agent

- Pydantics AI → the library that runs the loop so we don't rewrite what goes in and out of the model
- get_rules → A tiny helper that pulls the allowed strings out of a literal type; `from set` makes an unordered set `[?]`
- AgentBackend → A bag of helpers the agent can reach, such as the event sink and permission resolver.
- `async with` opens a managed run; `it-0` `[? likely: iter()]` is the library's own loop.
- `async for node in run` lets us step the graph one at a time `[?]`; the generator runs after async handle `[illegible fragment]`

---

## 2026-12-02 (continuation, top half of page 2) → 2026-12-03 header mid-page

- A model request step means the model `[steps?]` is about to choose what to do. The code handles every node kind one by one → that is with-route dispatch `[?]`
- Boundary → a safe pause point in the loop where the harness can step in.
- ~~non-event/api~~ A tagged union of small events
- An event is a tiny immutable note about something that happened. State → ~~two-three~~ fields `[?]`
- Slots → a memory-saver setting that fixes exactly which fields a class has. With slots, every object gets predefined storage, searching for the attributes declared in the class. You cannot add undeclared attributes. ~~flexible dictionaries → slot~~ `[?]`
- Tagged union → A group of related data shapes with a tag that tells you which one you have. The `|` operator builds a union type.
- Note: Python's runtime generally doesn't enforce type hints. It will still execute ~~with~~ without them; with the right tools, these hints can be read, flagged and set up in a way to halt execution.
- The harness owns the loop; the model proposes the next action.
- Everything that feels like an agent — tools, context, permissions — is glue around that 20 line core.

### 3rd December 2026

Sketch the harness

- pyproject.toml file → the project's settings file — its name, Python version, libraries and commands.

---

## 2026-12-03 (continuation page — undated, continues "Sketch the harness")

- click → a library for building terminal commands from small decorated functions
- Decorator → a small wrapper you place above a function to give it extra behavior

Structure of the TOML file:

- A TOML section header looks like `[name]`
- `[project.scripts]` creates a console script when the project is installed with uv `[?]`
- `decode = "decode.cli:cli"` → typing decode in a terminal starts the Python function on the right. The value is written as package.module:function
- The two dashed lines wrap the frontmatter on a skill file
- The two dashed lines wrap the settings block at the top of the file. YAML frontmatter is what is between the `---` delimiters.
- allowed-tools is a list of strings the gate checks before running

A click command group:

- `@click.group()` → turns this function into a group of terminal commands
- `@cli.command()` → adds the function to the group. It registers a new command inside that group.
- `@click.option(...)` describes a named command-line flag

Sequence for setting up and running a Python project from a fresh clone (e.g. clone the project from GitHub):

- read the dependencies from the project file
- hand the command group `[to]` the harness `[?]`
- launch the package with the module flag `[?]`
- measure the result with an evaluation check

---

## 2026-12-03 (continuation page — undated; "Pydantic gets its first deep dive here")

- with the result. Skills are three tiers of progressive disclosure — learn the core that are cheap `[?]`, open to instructions, then open what it carries.
- Anthropic guidance suggests keeping AGENTS.md under 300 lines (guard around 600) `[?]`, … 200 lines `[illegible middle]`. Pydantic gets its first deep dive here. BaseSettings `[regular]` `[?]` … BaseSettings `[reads]` env; SettingsConfigDict ignores extra keys, field aliasing, model validate checks typed values, SecretStr hides secrets, Literal limits choices, `model_fields_set` shows what the user supplied, and `object.__setattr__` helps on frozen models.
- Compaction boundary → the cut point that keeps a tool call together with its result when old messages are summarized. The boundary isn't a fixed position. We first create an initial halfway split, then we apply the compaction logic that must respect the tool-call boundaries.
- Micro-compaction swaps old tool outputs for short placeholders in memory; only relates to the recent tail. The other half endorses full compaction (plain summary).
- BaseSettings → A Pydantic class that reads its values from environment variables and a .env file, so it manages application settings; and SettingsConfigDict configures how settings are loaded and handled — it sets how to behave.
- SecretStr → A string Pydantic hides when printed, so API keys do not leak into your logs.
- Field → A way to give a setting a default and add rules.
- Semaphore → A counter that limits how many jobs may run at the same time.

---

## 2026-12-04

4th December 2026

- The state bones loop verbs. Steer drops a short note into the queue between actions. There are three input verbs: Steer drops a short note into the queue between actions; Allow — wait until the agent would stop; Abort → pops `[the pipe?]` and lands at the next safe boundary. The permission gate decides — allow, ask, or deny.
- Async generator → A function that hands out values one at a time and can also receive values sent back to it.
- Dataclass → a decorator that writes the boring setup code for a container of data.
- A permission request is a domain entry — a frozen, slotted dataclass, not a Pydantic model. `[Dependencies passed into the agent?]`
- In Python, Callable is a type hint used to describe functions. `Callable[[Event, Event], None]` describes a function taking an event and returning nothing. One helper is a function that receives events when something happens.
- Permission resolver = `Callable[[PermissionRequest], Awaitable[PermissionDecision]]`. The other helper decides whether a tool call is allowed; it may need to wait, so it is async. `Awaitable[...]` marks a value you must use with await.
- A plain Python function call would run immediately and crash on error. It cannot wait for a human or pause for approval. So the call should be deferred and checked, can pause for approval and come back as text through ModelReply so the model can try again.
- yield hands out a value at a boundary and receives whatever is sent back in; that is how steering reaches a paused loop. Ending the generator abruptly leaves no place to send a `[value back?]`.

### 2026-12-04 (continuation page — awaitable mechanics)

`value… awaiting result on awaitable vs async: follow the call. Only a coroutine expression can both give out and take in. Steer = yield Boundary.MODEL_REQUEST [?]`

- A domain entity is a plain Python object that represents something meaningful in your application's business logic. A Pydantic model is a Python object primarily used for data validation, parsing, and serialization. Pydantic is particularly useful at application boundaries where data enters or leaves your system. So you don't necessarily need Pydantic everywhere; instead you can use Pydantic to validate incoming data and then convert it into a domain entity.
- Calling an async function gets you a coroutine to be awaited. Awaiting gets you the result. Awaitable describes what the function gives back — it describes an object that can be awaited.
- Call the function → Get the coroutine object → Await that → Wait for the result → Receive the actual result.

```python
def fetch_name() -> Awaitable[str]:
    return get_name()   # ← returns a coroutine

name = await fetch_name()   # → gives the string

async def get_name() -> str:
    return "Delight"
```

---

## 2026-12-05

5th December 2026

- A step from a raw shell to a sandbox. A sandbox is an execution boundary: the working tree is the only thing it had `[?]`; only where the commands actually run changes. Nothing about the predictor changes.
- There is an isolation ladder → a plain child process, then a container, then a syscall-level sandbox, then a microVM. But there is one executor seam with three modes. Callers never `[change?]`.
- Seam = one small swap point where you can change behaviour without touching everything that calls it.

---

## [no date header — assigned 2026-12-08; sits between the 5th Dec and 9th Dec dated pages]

`change.` (page starts mid-sentence) A Protocol describes what a backend must do; and if local executor runs commands on the host when sandboxing is off, so the rest of the code is simple.

- The pieces that matter are the execution contracts, the container and hosted backends, the workspace mapper, and the executor and bash tools. You can swap the backend under a running turn and watch the downgrade move without the agent noticing.
- Executor is the single place where the words 'run this command' actually turn into a running process.
- Protocol → A description of the methods an object must have, without needing to inherit from a special base class. Protocol is structural typing so no special base class is needed. Use inheritance when you want shared implementation and Protocol when you want a shared interface.
- `asyncio.Queue[str]` is a type `[annotation]` describing a queue whose items are strings; a typed message you send mid-turn. `[Wait here until a safe moment.]` It describes the expected type while `asyncio.Queue()` creates an instance of that type.
- `items.append(await steering_queue.get())` — if the queue has nothing to give, instead of immediately failing, get() waits until an item becomes available. get() is an asynchronous operation: it returns an awaitable (specifically a coroutine). Await lets you append the actual instruction instead of the coroutine object itself. await pauses the current routine, not necessarily the whole application; hence while waiting, Python can let other asynchronous tasks run.
- `class SandboxBackend(Protocol)` → The backend is a Protocol, and an object fits if it has the required methods. Protocol is structural typing so no special base class is needed. Use inheritance when you want shared implementation and Protocol when you want a shared interface.

---

## 2026-12-09 (top half continues the 2026-12-08 material)

- `async def exec(self, *args: str, timeout=None) -> ExecResult` — this means we're declaring the method's interface without implementing its actual behavior. self refers to the current instance of the class. backend (DockerBackend) `[?]` — Pydantic AI `[?]` given automatically parses backend as list `[?]`, so self gives the method access to the object's attributes and other methods. `*args` allow a function or method to accept a variable number of positional arguments; they are collected into a tuple.
- Sandbox Executor drives one backend and reuses it across the session. The class wraps the backend behind a stable run seam. The user agent doesn't need to change when you replace the underlying backend, provided the executor's interface remains the same. SandboxExecutor is an intermediary.
- LocalExecutor really runs commands on the host in 'none' mode; it's a do-nothing stub. Host executor will return an ExecResult `[?]`. A Null Object is an object that provides the expected interface when normal functionality is unavailable. Instead of returning None when querying the executor, you get an error. Nope, None doesn't have a run() method `[?]`. You provide an object that implements the expected interface.
- docker exec starts a fresh process in a container for each call. Simpler execution model.

### 9th December 2026

Context Engineering

- Four components work together here — the context window itself, memory, skills, and LSP.
- Around the first threshold we micro compact — bulky tool outputs become short placeholders. Around the second we do a full compaction, building a condensed prefix plus the recent tail, with a boundary that keeps every tool call paired with its result.

---

## 2026-12-09 (continuation page top) → 10th December 2026 header

- There are two filenames the loader looks for — AGENTS_FILENAME and MISSION_FILENAME. A module constant is just a name bound to a value.
- files.py = finding memory files; settings.py = configuring memory limits.
- default_factory → A function that makes a fresh default value each time instead of sharing one object; e.g. a fresh new list every time you create a new Agent; Pydantic calls `list()` to create a fresh empty list.

```python
class Agent(BaseModel):
    tools: list = Field(default_factory=list)
# instead of:
class Agent(BaseModel):
    tools = []   # ← all agents would share the one list
# agent1 = Agent()   agent2 = Agent()
```

- Validator → A function Pydantic calls after loading data, to check or tidy it up.
- `object.__setattr__` → a low-level way to set a value on a frozen object while it is being built; a Python function that sets an attribute (property) on an object directly, bypassing the object's normal attribute setting restrictions. e.g. `object.__setattr__(user, "name", "Peter")`. It is used when normal assignment is restricted or when implementing custom descriptor behaviour; e.g. your agent's internal runner needs to update the run counter after completing a run.

### 10th December 2026

Subagents are context engineering + YAML frontmatter; e.g. Markdown plus YAML frontmatter.

- Personas are limited to git commands; explorer is read-only and cannot recurse or ask. Fan-out uses asyncio.gather.

---

## 2026-12-10 (continuation page — single flight / fan-out budget)

- Under a semaphore of four, at most 6 prompts, a per-child report cap derived from roughly 16000 bytes, retry-once, and a gather+report footer.
- Single flight: making sure duplicate requests share one piece of work instead of doing it twice.
- The shared 16000 byte budget is divided by the number of prompts, giving a per-child cap. `[16000 ÷ n?]`
- The scouts work at once and their reports are collected together — asyncio.gather runs coroutines concurrently.
- `object.__setattr__(self, "allow_rules", self.parse_rules(self.allow))` calculates the agent's permission rules from self.allow and stores the result in an attribute called allow_rules.
