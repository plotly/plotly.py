from __future__ import annotations

import json
from pathlib import Path

import pytest

from .harness import REPO_ROOT
from .lsp import LanguageServer

HOVER_DOCUMENTATION = [
    ("Color", "Color", "rejected at runtime"),
    ("Colorscale", "Colorscale", "[position, colour] pairs"),
    ("Datum", "Datum", "One data point"),
    ("DataFrame", "DataFrame", "narwhals"),
    ("ArrayLike", "ArrayLike[float]", "integer indexing"),
]


@pytest.mark.parametrize("name, annotation, phrase", HOVER_DOCUMENTATION)
def test_vocabulary_hover_explains_the_type(
    name: str, annotation: str, phrase: str, tmp_path: Path
) -> None:
    config = {"extraPaths": [str(REPO_ROOT)]}
    (tmp_path / "pyrightconfig.json").write_text(json.dumps(config))
    source = tmp_path / "hover.py"
    source.write_text(f"from plotly.types import {name}\n\nvalue: {annotation}\n")
    with LanguageServer(tmp_path) as server:
        hover = server.hover(source, line=2, character=len("value: ") + 1)
    assert phrase in hover
