from __future__ import annotations

import subprocess
from pathlib import Path

import pytest

from .harness import REPO_ROOT, activated


@pytest.fixture(scope="session")
def wheel(tmp_path_factory: pytest.TempPathFactory) -> Path:
    dist = tmp_path_factory.mktemp("dist")
    subprocess.run(
        ["uv", "build", "--wheel", "--out-dir", str(dist)], cwd=REPO_ROOT, check=True
    )
    (built,) = dist.glob("*.whl")
    return built


@pytest.fixture(scope="session")
def installed_venv(wheel: Path, tmp_path_factory: pytest.TempPathFactory) -> Path:
    venv = tmp_path_factory.mktemp("installed") / "venv"
    subprocess.run(["uv", "venv", str(venv)], check=True)
    subprocess.run(
        ["uv", "pip", "install", str(wheel)], env=activated(venv), check=True
    )
    return venv
