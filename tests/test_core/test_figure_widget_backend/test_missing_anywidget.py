import subprocess
import sys
from textwrap import dedent

import pytest


def test_import_figurewidget_without_anywidget():
    # A fresh interpreter avoids reusing a widget imported by another test.
    subprocess.run(
        [
            sys.executable,
            "-c",
            dedent("""
                import sys
                import pytest

                sys.modules["anywidget"] = None
                from plotly.graph_objects import *

                with pytest.raises(ImportError, match="anywidget"):
                    FigureWidget()
            """),
        ],
        check=True,
    )


def test_import_figurewidget_with_anywidget():
    anywidget = pytest.importorskip("anywidget", exc_type=ModuleNotFoundError)
    from plotly import graph_objects as go

    assert "FigureWidget" in go.__all__
    assert isinstance(go.FigureWidget(), anywidget.AnyWidget)
