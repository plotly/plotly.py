"""
Types for annotating code that uses plotly.py.

Everything a type checker needs is exported from this one module.
"""

# underscore-prefixed so that `from plotly.types import *` only imports types
import importlib as _importlib
import typing as _typing

from ._common import *  # noqa: F403

if _typing.TYPE_CHECKING:
    from ._generated import *  # noqa: F403
else:

    def __getattr__(name):
        return getattr(_importlib.import_module("._generated", __name__), name)
