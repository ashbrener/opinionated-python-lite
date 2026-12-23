from __future__ import annotations

import argparse
import sys
from pathlib import Path

from tidy_names.renames import FolderError, apply_renames, plan_renames


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Give the files in a folder tidy names.")
    parser.add_argument("folder", type=Path)
    parser.add_argument("--apply", action="store_true", help="rename the files; without it, only show the plan")
    args = parser.parse_args(argv)
    try:
        renames = plan_renames(args.folder)
        if args.apply:
            apply_renames(renames)
    except FolderError as problem:
        print(f"tidy-names: {problem}", file=sys.stderr)
        return 2
    for rename in renames:
        print(f"{rename.source.name} -> {rename.target.name}")
    return 1 if renames and not args.apply else 0
