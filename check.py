# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""
Check the pack: the skills are well formed, and what they tell people to do really works.

  uv run check.py    exit 0: all good, 1: something is wrong, 2: could not run
"""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).parent
EXAMPLE = ROOT / "example"
GATE = (
    ["ruff", "format", "--check", ".", "../check.py"],
    ["ruff", "check", ".", "../check.py"],
    ["pyrefly", "check"],
    ["pytest", "-q"],
)


def in_example(*args: str, stdin: str | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["uv", "run", "--quiet", *args],
        cwd=EXAMPLE,
        input=stdin,
        text=True,
        capture_output=True,
        check=False,
    )


def code_blocks(text: str, language: str) -> list[str]:
    return re.findall(rf"^```{language}\n(.*?)^```$", text, re.MULTILINE | re.DOTALL)


def check_skill(path: Path, readme: str) -> list[str]:
    """
    A skill's name matches its folder, the README lists it, and its Python passes the pack's own rules.
    """
    name = path.parent.name
    text = path.read_text(encoding="utf-8")
    problems: list[str] = []
    header = re.match(r"---\nname: (\S+)\ndescription: (.+)\n---\n", text)
    if not header:
        return [f"{name}: needs a header with a name and a one-line description"]
    if header[1] != name:
        problems.append(f"{name}: the header calls it {header[1]}")
    if len(header[2]) > 1024:
        problems.append(f"{name}: the description is over 1024 characters")
    if f"skills/{name}/SKILL.md" not in readme:
        problems.append(f"{name}: README.md does not link to it")
    for block in code_blocks(text, "python"):
        for command in (["ruff", "check"], ["ruff", "format", "--check"]):
            done = in_example(*command, "--stdin-filename", "src/block.py", "-", stdin=block)
            if done.returncode:
                problems.append(f"{name}: its example fails `{' '.join(command)}`\n{done.stdout}{done.stderr}")
    return problems


def check_settings() -> list[str]:
    """
    The settings py-setup hands out are the ones the example runs with.
    """
    given = tomllib.loads("\n".join(code_blocks((ROOT / "skills/py-setup/SKILL.md").read_text(), "toml")))
    used = tomllib.loads((EXAMPLE / "pyproject.toml").read_text())
    if given.get("tool") != used.get("tool"):
        return ["py-setup: its settings differ from example/pyproject.toml"]
    return []


def main() -> int:
    if not shutil.which("uv"):
        print("check: uv is not installed, see https://docs.astral.sh/uv/", file=sys.stderr)
        return 2
    skills = sorted(ROOT.glob("skills/*/SKILL.md"))
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    problems = check_settings()
    for path in skills:
        problems += check_skill(path, readme)
    for command in GATE:
        done = in_example(*command)
        if done.returncode:
            problems.append(f"example: `{' '.join(command)}` fails\n{done.stdout}{done.stderr}")
    for problem in problems:
        print(f"check: {problem}", file=sys.stderr)
    if not problems:
        print(f"check: all good, {len(skills)} skills")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
