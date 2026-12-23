# opinionated-python-lite

Four skills in `skills/`, a worked example in `example/`, and `check.py`, which proves they agree. `README.md` says what
the pack is for; `TASKS.md` says what is next.

## Rules

- **Lite stays lite.** A skill fits in about 100 lines. A fifth skill needs the owner's yes.
- **Plain Python only.** Anything about one framework belongs in that framework's pack.
- **A rule `ruff` or `pyrefly` can enforce is a setting in `py-setup`**, not a sentence.
- Each skill stands alone, because people can install just one.
- A setting changes in `py-setup` and in `example/pyproject.toml` together.
- Nothing about the projects that use the pack goes in here: no names, no paths, no examples taken from them.
- No AI attribution in commits, PRs or docs.

## Before a commit

`uv run check.py`. There is no CI yet.
