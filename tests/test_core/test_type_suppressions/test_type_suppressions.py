"""
Temporary guardrail for the type annotation rollout, to be deleted by the pull request that completes it.

Fails if the typed parts of plotly silence a type error instead of fixing it.
"""

from __future__ import annotations

import ast
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
TYPED_DIRECTORIES = ["plotly/colors", "plotly/types"]
DIRECTIVES = ("type: ignore", "pyright: ignore", "ty: ignore", "cast(")


def test_typed_directories_exist() -> None:
    assert [d for d in TYPED_DIRECTORIES if not (REPO_ROOT / d).is_dir()] == []


def test_typed_code_does_not_silence_type_errors() -> None:
    offenders = [
        f"{path.relative_to(REPO_ROOT)}:{number}"
        for directory in TYPED_DIRECTORIES
        for path in sorted((REPO_ROOT / directory).rglob("*.py"))
        for number, line in enumerate(path.read_text().splitlines(), start=1)
        if any(directive in line for directive in DIRECTIVES)
    ]
    assert offenders == []


def test_unverified_marker_stays_out_of_signatures() -> None:
    tree = ast.parse((REPO_ROOT / "plotly/basedatatypes.py").read_text())
    offenders = []
    for function in ast.walk(tree):
        if not isinstance(function, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        arguments = function.args
        parameters = [
            *arguments.posonlyargs,
            *arguments.args,
            *arguments.kwonlyargs,
            *filter(None, [arguments.vararg, arguments.kwarg]),
        ]
        annotations = [p.annotation for p in parameters] + [function.returns]
        if any("_Unverified" in ast.unparse(a) for a in annotations if a is not None):
            offenders.append(f"{function.name}:{function.lineno}")
    assert offenders == []
