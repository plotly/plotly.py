from __future__ import annotations

import json
import os
import subprocess
import sys
import zipfile
from pathlib import Path

import pytest

from .harness import REPO_ROOT

COMPLETENESS_FLOOR = 0.470


@pytest.fixture(scope="module")
def wheel(tmp_path_factory: pytest.TempPathFactory) -> Path:
    dist = tmp_path_factory.mktemp("dist")
    subprocess.run(
        ["uv", "build", "--wheel", "--out-dir", str(dist)], cwd=REPO_ROOT, check=True
    )
    (built,) = dist.glob("*.whl")
    return built


def test_wheel_ships_py_typed(wheel: Path) -> None:
    assert "plotly/py.typed" in zipfile.ZipFile(wheel).namelist()


def test_completeness_does_not_regress(wheel: Path, tmp_path: Path) -> None:
    venv = tmp_path / "venv"
    scripts = venv / ("Scripts" if os.name == "nt" else "bin")
    activated = {
        **os.environ,
        "VIRTUAL_ENV": str(venv),
        "PATH": os.pathsep.join([str(scripts), os.environ["PATH"]]),
    }
    subprocess.run(["uv", "venv", str(venv)], check=True)
    subprocess.run(["uv", "pip", "install", str(wheel)], env=activated, check=True)
    completed = subprocess.run(
        [sys.executable, "-m", "pyright", "--verifytypes", "plotly"]
        + ["--ignoreexternal", "--outputjson"],
        cwd=tmp_path,
        env=activated,
        capture_output=True,
        text=True,
    )
    score = json.loads(completed.stdout)["typeCompleteness"]["completenessScore"]
    assert score >= COMPLETENESS_FLOOR
