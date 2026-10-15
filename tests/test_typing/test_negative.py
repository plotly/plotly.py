from __future__ import annotations

from pathlib import Path

import pytest

from .harness import mypy_error_lines, pyright_error_lines

NEGATIVE_DIR = Path(__file__).resolve().parent / "negative"
MARKER = "# expect-error"
CHECKERS = {"mypy": mypy_error_lines, "pyright": pyright_error_lines}


def expected_error_lines(path: Path) -> set[int]:
    return {
        number
        for number, line in enumerate(path.read_text().splitlines(), start=1)
        if MARKER in line
    }


@pytest.mark.parametrize("checker", CHECKERS)
def test_errors_land_exactly_on_marked_lines(checker: str) -> None:
    files = sorted(NEGATIVE_DIR.glob("*.py"))
    expected = {path: lines for path in files if (lines := expected_error_lines(path))}
    assert CHECKERS[checker](files) == expected
