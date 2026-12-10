"""
Temporary guardrail for the type annotation rollout, to be deleted by the pull request that completes it.

Fails if the typed parts of plotly silence a type error instead of fixing it.
"""

from __future__ import annotations

import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
TYPED_PATHS = ["plotly/colors", "plotly/types", "plotly/basedatatypes.py"]
DIRECTIVE = re.compile(r"type: ignore|pyright: ignore|ty: ignore|\bcast\(")


def python_files(path: Path) -> list[Path]:
    return [path] if path.is_file() else sorted(path.rglob("*.py"))


def test_typed_paths_exist() -> None:
    assert [p for p in TYPED_PATHS if not (REPO_ROOT / p).exists()] == []


def test_typed_code_does_not_silence_type_errors() -> None:
    offenders = [
        f"{path.relative_to(REPO_ROOT)}:{number}"
        for typed_path in TYPED_PATHS
        for path in python_files(REPO_ROOT / typed_path)
        for number, line in enumerate(path.read_text().splitlines(), start=1)
        if DIRECTIVE.search(line)
    ]
    assert offenders == []
