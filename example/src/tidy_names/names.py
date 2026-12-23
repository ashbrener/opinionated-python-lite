"""
What counts as a tidy name.
"""

from __future__ import annotations

import re


def tidy(name: str) -> str:
    """
    Lower case, with one dash for each run of spaces, underscores and dashes.
    """
    return re.sub(r"[\s_-]+", "-", name.strip()).lower()
