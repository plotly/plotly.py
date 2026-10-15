from __future__ import annotations

from .harness import REPO_ROOT

TYPED_SURFACE = [
    "plotly/colors",
    "plotly/types",
    "tests/test_typing/installed",
    "tests/test_typing/positive",
    "tests/test_typing/negative",
]
DIRECTIVES = ("type: ignore", "pyright: ignore", "cast(")


def test_typed_surface_paths_exist() -> None:
    assert [d for d in TYPED_SURFACE if not (REPO_ROOT / d).is_dir()] == []


def test_typed_surface_has_no_suppression_directives() -> None:
    offenders = [
        f"{path.relative_to(REPO_ROOT)}:{number}"
        for directory in TYPED_SURFACE
        for path in sorted((REPO_ROOT / directory).rglob("*.py"))
        for number, line in enumerate(path.read_text().splitlines(), start=1)
        if any(directive in line for directive in DIRECTIVES)
    ]
    assert offenders == []
