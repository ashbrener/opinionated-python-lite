# opinionated-python-lite

Four short [Agent Skills](https://agentskills.io) that make a coding agent write small Python projects the same way
every time. They cover scripts, command-line tools and libraries, and assume no web framework.

| Skill | What it settles |
|---|---|
| [`py-setup`](skills/py-setup/SKILL.md) | Script or package, `uv`, the `ruff`, `pyrefly` and `pytest` settings, the one-line check |
| [`py-style`](skills/py-style/SKILL.md) | Modules, imports, types, docstrings, errors, passing in dependencies |
| [`py-test`](skills/py-test/SKILL.md) | Failing test first, real files and real commands, when to fake |
| [`py-cli`](skills/py-cli/SKILL.md) | `argparse`, exit codes, output, showing the plan before changing anything |

```mermaid
flowchart LR
    setup["py-setup<br/>once per project"] --> style["py-style<br/>every change"]
    style --> test["py-test<br/>every change"]
    setup --> cli["py-cli<br/>if it is a command"]
    cli --> test
    test --> gate{{"ruff, pyrefly, pytest"}}
```

## Install

In the project that should use them:

```bash
npx skills add ashbrener/opinionated-python-lite
```

Add `--skill py-style` to take just one. Each skill stands alone.

## The example

[`example/`](example/README.md) is a small tool built by these rules, with the settings from `py-setup` and the code
from `py-cli`. It is there to prove the rules work together, and to copy from.

## Where it fits

This is the plain-Python base. A framework pack goes on top of it and wins where the two differ. For Django, use
[op-django](https://github.com/dvf/opinionated-django) by Daniel van Flymen, which shares its tools (`uv`, `ruff`,
`pyrefly`, `pytest`) and its rules on absolute imports and passing in dependencies. Several rules here were learned
there.

One setting differs: lines are 120 characters here and 100 in op-django. A project keeps the length it already has.

## Working on it

[`AGENTS.md`](AGENTS.md) has the rules for changing the pack and [`TASKS.md`](TASKS.md) says what is next. Before a
commit:

```bash
uv run check.py
```

It checks that every skill is well formed, that the code in each one passes the pack's own rules, that the settings in
`py-setup` are the ones the example uses, and that the example passes its lint, type and test checks.
