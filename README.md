# opinionated-python-lite

Four short [Agent Skills](https://agentskills.io) that make a coding agent write small Python projects the same way
every time. They cover scripts, command-line tools and libraries, and assume no web framework.

Left alone, an agent picks a new layout, a new test style and a new way to report errors in every project. These skills
settle those choices once, so any project you open looks like the last one.

- [The skills](#the-skills)
- [Install](#install)
- [What a project looks like](#what-a-project-looks-like)
- [The rules that matter most](#the-rules-that-matter-most)
- [The example](#the-example)
- [Where it fits](#where-it-fits)
- [Working on it](#working-on-it)
- [Licence](#licence)

## The skills

| Skill | When the agent uses it | What it settles |
|---|---|---|
| [`py-setup`](skills/py-setup/SKILL.md) | Starting a project, or changing its dependencies or settings | Script or package, `uv`, the `ruff`, `pyrefly` and `pytest` settings, the one-line check |
| [`py-style`](skills/py-style/SKILL.md) | Writing, changing or reviewing Python | Modules, imports, types, docstrings, errors, passing in dependencies |
| [`py-test`](skills/py-test/SKILL.md) | Adding tests or fixing a bug | Failing test first, real files and real commands, when to fake |
| [`py-cli`](skills/py-cli/SKILL.md) | Building something people, hooks or CI will run | `argparse`, exit codes, output, showing the plan before changing anything |

```mermaid
flowchart LR
    setup["py-setup<br/>once per project"] --> pystyle["py-style<br/>every change"]
    pystyle --> test["py-test<br/>every change"]
    setup --> cli["py-cli<br/>if it is a command"]
    cli --> test
    test --> gate{{"ruff, pyrefly, pytest"}}
```

## Install

You need [`uv`](https://docs.astral.sh/uv/) for the projects and Node.js for the installer. In the project that should
use the skills:

```bash
npx skills add ashbrener/opinionated-python-lite
```

- **Just one:** add `--skill py-style`. Each skill stands alone.
- **Update:** `npx skills update`.
- **Use it:** ask for the work as usual. The agent picks the skill from its description. To make sure, name it: "set this
  up with `py-setup`".

The skills go into that project and are committed with it, so everyone who works there gets the same ones.

## What a project looks like

`py-setup` starts with one question: script or package?

```mermaid
flowchart TD
    start["New Python project"] --> one{"One job, one file, and<br/>other places copy or run it?"}
    one -- "yes" --> script["Script<br/>name.py in the root"]
    one -- "no" --> package["Package<br/>src/package/, one module per concern"]
    script -- "gains a second concern" --> package
```

A package ends up like this:

```text
my-tool/
├── pyproject.toml     # dependencies and every tool's settings
├── uv.lock            # exact versions, committed
├── AGENTS.md          # holds the one-line check
├── src/my_tool/
│   ├── __main__.py    # python -m my_tool
│   ├── cli.py         # reads arguments, returns an exit code
│   └── <concern>.py   # the work, one module per concern
└── tests/
    ├── conftest.py    # shared fixtures
    └── test_*.py
```

Every project has the same check, and it passes before a commit:

```bash
uv run ruff format . && uv run ruff check . && uv run pyrefly check && uv run pytest
```

| Tool | Its job |
|---|---|
| [`uv`](https://docs.astral.sh/uv/) | Python versions, dependencies, running things |
| [`ruff`](https://docs.astral.sh/ruff/) | Formatting and lint |
| [`pyrefly`](https://pyrefly.org/) | Types |
| [`pytest`](https://docs.pytest.org/) | Tests |

## The rules that matter most

The skills hold the full list. These shape a project the most:

- **One concern per module, named after it.** Split on a second concern, not on length. Many modules go in
  folders by subject.
- **Pass things in.** A function takes the folder, client or clock it needs, so a test can hand it another.
- **One exception class for problems the user can fix**, caught once at the edge. Anything else is a bug and crashes.
- **Tests use real files and real commands.** Only the network, and things that cost money or send messages, are faked.
- **Work out the plan, then do it.** A command that changes things shows its plan until told `--apply`.

The last three meet in a command-line tool like this:

```mermaid
flowchart LR
    args["Arguments"] --> main["cli.py: main"]
    main --> plan["Work out the plan"]
    plan -- "FolderError" --> two["One line on stderr<br/>exit 2"]
    plan --> apply{"--apply?"}
    apply -- "no" --> show["Show the plan<br/>exit 1 if there is work, else 0"]
    apply -- "yes" --> do["Do it<br/>exit 0"]
```

## The example

[`example/`](example/README.md) is a small tool built by these rules, with the settings from `py-setup` and the code from
`py-cli`. It is there to prove the rules work together, and to copy from.

```bash
cd example
uv run tidy-names --help
uv run pytest
```

## Where it fits

This is the plain-Python base. A framework pack goes on top of it and wins where the two differ.

```mermaid
flowchart BT
    lite["opinionated-python-lite<br/>plain Python"]
    django["op-django<br/>Django"] -. "same tools, own copies<br/>of the shared rules" .-> lite
```

For Django, use [op-django](https://github.com/dvf/opinionated-django) by Daniel van Flymen. It shares this pack's tools
and its rules on absolute imports and passing in dependencies, and several rules here were learned there. The two are
separate: neither needs the other installed.

One setting differs: lines are 120 characters here and 100 in op-django. A project keeps the length it already has.

## Working on it

[`AGENTS.md`](AGENTS.md) has the rules for changing the pack and [`TASKS.md`](TASKS.md) says what is next. Before a
commit:

```bash
uv run check.py
```

It fails unless what the skills say really works:

```mermaid
flowchart LR
    check["check.py"] --> form["Each skill is well formed<br/>and linked from this page"]
    check --> code["The Python in each skill<br/>passes the pack's own lint"]
    check --> same["The settings in py-setup are<br/>the ones the example uses"]
    check --> example["The example passes<br/>lint, types and tests"]
```

```text
skills/<name>/SKILL.md   # one skill each
example/                 # the worked example
check.py                 # proves the two agree
```

## Licence

[MIT](LICENSE): use it, change it and share it freely, and keep the copyright line.
