"""
Types for annotating code that uses plotly.py.

Everything a type checker needs is exported from this one module, whether it
is written by hand or generated from the plotly.js schema.
"""

from ._common import ArrayLike, Color, Colorscale, DataFrame, Datum

__all__ = [
    "ArrayLike",
    "Color",
    "Colorscale",
    "DataFrame",
    "Datum",
]
