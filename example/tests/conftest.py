from __future__ import annotations

import subprocess
import sys
from collections.abc import Callable
from pathlib import Path

import pytest

TidyNames = Callable[..., subprocess.CompletedProcess[str]]


@pytest.fixture
def tidy_names() -> TidyNames:
    """
    The real command, run the way a person would.
    """

    def run_command(folder: Path, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, "-m", "tidy_names", str(folder), *args],
            text=True,
            capture_output=True,
            check=False,
        )

    return run_command
