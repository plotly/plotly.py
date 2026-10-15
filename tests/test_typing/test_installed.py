from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

from .harness import venv_scripts

SMOKE = Path(__file__).resolve().parent / "installed" / "smoke.py"


def test_pyright_users_see_no_errors(installed_venv: Path, tmp_path: Path) -> None:
    source = shutil.copy(SMOKE, tmp_path)
    completed = subprocess.run(
        [sys.executable, "-m", "pyright", "--outputjson"]
        + ["--pythonpath", str(venv_scripts(installed_venv) / "python"), source],
        cwd=tmp_path,
        capture_output=True,
        text=True,
    )
    diagnostics = json.loads(completed.stdout)["generalDiagnostics"]
    assert [d["message"] for d in diagnostics if d["severity"] == "error"] == []


def test_strict_mypy_users_see_only_calls_to_untyped_functions(
    installed_venv: Path, tmp_path: Path
) -> None:
    source = shutil.copy(SMOKE, tmp_path)
    completed = subprocess.run(
        [sys.executable, "-m", "mypy", "--strict", "--output", "json"]
        + ["--python-executable", str(venv_scripts(installed_venv) / "python"), source],
        cwd=tmp_path,
        capture_output=True,
        text=True,
    )
    records = [json.loads(line) for line in completed.stdout.splitlines()]
    unexpected = [
        (record["code"], record["message"])
        for record in records
        if record["severity"] == "error" and record["code"] != "no-untyped-call"
    ]
    assert unexpected == []
