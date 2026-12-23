from __future__ import annotations

import pytest

from tidy_names.names import tidy


@pytest.mark.parametrize(
    ("name", "expected"),
    [
        ("report.txt", "report.txt"),
        ("My File.txt", "my-file.txt"),
        ("my__big  file.txt", "my-big-file.txt"),
        (" padded.txt ", "padded.txt"),
    ],
)
def test_tidy(name: str, expected: str) -> None:
    assert tidy(name) == expected


def test_a_tidy_name_stays_the_same() -> None:
    once = tidy("My _ File.TXT")
    assert tidy(once) == once
