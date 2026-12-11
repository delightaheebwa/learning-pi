<!-- provenance: status=synthesis | source=raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md (pp. 2–3, dated 2026-12-03; reviewed 2026-12-04) | verified-by=— | date=2026-12-04 -->
# pyproject.toml, Console Scripts & Click Entry Points

**Insight:** a project declares itself in one file (`pyproject.toml`), becomes a **command name** through `[project.scripts]` (`package.module:function`), and grows a command tree through click's group/command decorators — three separate layers that are easy to mistake for one.

## The project file

*"pyproject.toml file → the project's settings file — its name, Python version, libraries and commands."*

- **TOML section headers** look like `[name]` — *"A TOML section header looks like `[name]`"*. Everything under a header belongs to that table.
- **`[project.scripts]`** creates a console script when the project is installed with `uv` `[?]`. It is the layer that turns a Python function into a shell command.
- **`decode = "decode.cli:cli"`** — *"typing decode in a terminal starts the Python function on the right. The value is written as package.module:function."* Note the separator: a **colon** before the function (`module:function`), and dots inside the module path.

## The click layer

- **click** — *"a library for building terminal commands from small decorated functions"*.
- **Decorator** — *"a small wrapper you place above a function to give it extra behavior"*.
- `@click.group()` — turns a function into a **group** of terminal commands.
- `@cli.command()` — *"adds the function to the group. It registers a new command inside that group."*
- `@click.option(...)` — describes a **named command-line flag**.

The three decorators build three different things, in order: the tree (`group`), its leaves (`command`), and each leaf's interface (`option`). Only the group is named in `[project.scripts]`; the commands are reached as `decode <command>`.

## Fresh clone → running harness

The notebook's sequence, as four steps:

1. **Read the dependencies** from the project file.
2. **Hand the command group `[to]` the harness** `[?]` — the CLI is the harness's entry point, so the group is what wires it up.
3. **Launch the package with the module flag** `[?]` — running a package as a module rather than relying on cwd.
4. **Measure the result with an evaluation check** — the run ends in an eval, not in a printout.

Step 4 is the one worth keeping: a harness you cannot evaluate is a demo.

## Failure regime

- **Editing the installed environment instead of the project file.** The dependency exists and the fresh clone does not have it — the local run passes and the reinstall fails.
- **`module.function` instead of `module:function`.** The entry point silently resolves to a non-existent attribute; the command is missing rather than the code being wrong.
- **A group with nothing registered.** Invoking the bare group prints usage — which reads like a broken install, not a missing `@cli.command()`.
- **Two entry points for one function.** Two command names, one implementation, and no place where "the" CLI is defined; drift is inevitable.

## My understanding

> **status=learner-note.** Verbatim notebook lines (3 Dec pages), `[?]` flags kept.

- "pyproject.toml file → the project's settings file — its name, Python version, libraries and commands."
- "A TOML section header looks like `[name]`"
- "`[project.scripts]` creates a console script when the project is installed with uv `[?]`"
- "`decode = \"decode.cli:cli\"` → typing decode in a terminal starts the Python function on the right. The value is written as package.module:function"
- "click → a library for building terminal commands from small decorated functions"
- "Decorator → a small wrapper you place above a function to give it extra behavior"
- "`@click.group()` → turns this function into a group of terminal commands"
- "`@cli.command()` → adds the function to the group. It registers a new command inside that group."
- "`@click.option(...)` describes a named command-line flag"
- "read the dependencies from the project file / hand the command group `[to]` the harness `[?]` / launch the package with the module flag `[?]` / measure the result with an evaluation check"

**Source framing:** the `uv` attribution and steps 2–3 carry `[?]` in the transcription; they are kept as the learner wrote them. That `pyproject.toml` is a *packaging* standard (PEP 621) rather than a uv-specific file is external framing, not a correction of the note.

## Sources

- `raw/sources/2026-12-11 - notebook - agent-harness-build-notes-2026-12-02-to-12-10.md`, pp. 2–3 ("3rd December 2026 / Sketch the harness" plus its continuation page), reviewed 2026-12-04. Definitions are the learner's; the layer split in the insight is synthesis.
