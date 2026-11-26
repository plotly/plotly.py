"""
Types for annotating code that uses plotly.py.

Everything a type checker needs is exported from this one module, whether it is written by hand or generated from the plotly.js schema.
"""

from ._common import ArrayLike, Color, Colorscale, DataFrame, Datum
from ._generated import (
    AxisType,
    Calendar,
    Dash,
    PatternShape,
    Trace,
    TraceType,
    TransitionEasing,
    XRef,
    YRef,
)

__all__ = [
    "ArrayLike",
    "AxisType",
    "Calendar",
    "Color",
    "Colorscale",
    "DataFrame",
    "Dash",
    "Datum",
    "PatternShape",
    "Trace",
    "TraceType",
    "TransitionEasing",
    "XRef",
    "YRef",
]
