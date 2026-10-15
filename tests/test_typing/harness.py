from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]


def venv_scripts(venv: Path) -> Path:
    return venv / ("Scripts" if os.name == "nt" else "bin")


def activated(venv: Path) -> dict[str, str]:
    return {
        **os.environ,
        "VIRTUAL_ENV": str(venv),
        "PATH": os.pathsep.join([str(venv_scripts(venv)), os.environ["PATH"]]),
    }


def mypy_error_lines(files: list[Path]) -> dict[Path, set[int]]:
    completed = subprocess.run(
        [sys.executable, "-m", "mypy", "--output", "json", *map(str, files)],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
    )
    lines: dict[Path, set[int]] = {}
    for record in map(json.loads, completed.stdout.splitlines()):
        if record["severity"] == "error":
            lines.setdefault(REPO_ROOT / record["file"], set()).add(record["line"])
    return lines


def pyright_error_lines(files: list[Path]) -> dict[Path, set[int]]:
    completed = subprocess.run(
        [sys.executable, "-m", "pyright", "--outputjson", *map(str, files)],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
    )
    lines: dict[Path, set[int]] = {}
    for diagnostic in json.loads(completed.stdout)["generalDiagnostics"]:
        if diagnostic["severity"] == "error":
            lines.setdefault(Path(diagnostic["file"]), set()).add(
                diagnostic["range"]["start"]["line"] + 1
            )
    return lines
