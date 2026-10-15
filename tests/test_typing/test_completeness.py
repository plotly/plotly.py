from __future__ import annotations

import json
import subprocess
import sys
import zipfile
from pathlib import Path

from .harness import activated

COMPLETENESS_FLOOR = 0.248


def test_wheel_ships_py_typed(wheel: Path) -> None:
    shipped = zipfile.ZipFile(wheel).namelist()
    assert "plotly/py.typed" in shipped
    assert "_plotly_utils/py.typed" in shipped


def test_completeness_does_not_regress(installed_venv: Path, tmp_path: Path) -> None:
    completed = subprocess.run(
        [sys.executable, "-m", "pyright", "--verifytypes", "plotly"]
        + ["--ignoreexternal", "--outputjson"],
        cwd=tmp_path,
        env=activated(installed_venv),
        capture_output=True,
        text=True,
    )
    score = json.loads(completed.stdout)["typeCompleteness"]["completenessScore"]
    assert score >= COMPLETENESS_FLOOR
