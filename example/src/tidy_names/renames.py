"""
Work out which files to rename, and rename them.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from tidy_names.names import tidy


class FolderError(Exception):
    """
    The folder can't be tidied as it is. The message says what to fix.
    """


@dataclass(frozen=True)
class Rename:
    source: Path
    target: Path


def plan_renames(folder: Path) -> list[Rename]:
    """
    List the renames a folder needs. Hidden files and folders keep their names.
    """
    if not folder.is_dir():
        raise FolderError(f"{folder} is not a folder")
    renames: list[Rename] = []
    taken: dict[str, str] = {}
    for path in sorted(folder.iterdir()):
        keep = path.name.startswith(".") or not path.is_file()
        name = path.name if keep else tidy(path.name)
        # Some disks treat upper and lower case as the same name.
        other = taken.setdefault(name.lower(), path.name)
        if other != path.name:
            raise FolderError(f"{other} and {path.name} would both be called {name}. Rename one of them first.")
        if name != path.name:
            renames.append(Rename(path, path.with_name(name)))
    return renames


def apply_renames(renames: list[Rename]) -> None:
    for rename in renames:
        rename.source.rename(rename.target)
