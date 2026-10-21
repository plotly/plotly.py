from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

from .harness import venv_scripts

PALETTES = [
    "plotly.colors.cyclical.Twilight",
    "plotly.colors.cyclical.Twilight_r",
    "plotly.colors.qualitative.Set1",
    "plotly.colors.sequential.Blues",
    "plotly.colors.sequential.Viridis",
    "plotly.colors.sequential.thermal",
    "plotly.colors.diverging.RdBu",
    "plotly.colors.plotlyjs.Bluered",
    "plotly.colors.carto.Burg",
]


@pytest.mark.parametrize("palette", PALETTES)
def test_palettes_display_the_color_alias(
    palette: str, installed_venv: Path, tmp_path: Path
) -> None:
    source = tmp_path / "display.py"
    source.write_text(f"import plotly.colors\n\nwrong: int = {palette}\n")
    completed = subprocess.run(
        [sys.executable, "-m", "pyright", "--outputjson"]
        + ["--pythonpath", str(venv_scripts(installed_venv) / "python"), str(source)],
        cwd=tmp_path,
        capture_output=True,
        text=True,
    )
    (diagnostic,) = json.loads(completed.stdout)["generalDiagnostics"]
    assert 'Type "list[Color]"' in diagnostic["message"]
