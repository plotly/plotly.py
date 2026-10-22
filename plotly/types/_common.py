"""
Types written by hand and used across plotly's type annotations.
"""

from __future__ import annotations

from collections.abc import Sequence
from datetime import date
from typing import TYPE_CHECKING, IO, Protocol, SupportsFloat, TypeVar

from typing_extensions import Never, NotRequired, TypeAlias, TypedDict

if TYPE_CHECKING:
    from narwhals.typing import IntoDataFrame

__all__ = [
    "ArrayLike",
    "Color",
    "Colorscale",
    "DataFrame",
    "Datum",
    "ImageLike",
    "TypedArraySpec",
]

Color: TypeAlias = str
"""
A CSS colour string: a hex code, a named colour, or a function such as rgb(), hsl(), hwb(), lab(), lch() or var(--name).

Invalid colours are rejected at runtime, rather than by the type checker.
"""

Colorscale: TypeAlias = str | Sequence[Color] | Sequence[Sequence[float | Color]]
"""
A way to map numbers to colours. Any one of:

- a built-in name such as "Viridis"; append _r to reverse it ("Viridis_r")
- a list of colours, spread evenly: ["red", "white", "blue"]
- a list of [position, colour] pairs with positions from 0 to 1: [[0, "red"], [0.5, "white"], [1, "blue"]]
"""

Datum: TypeAlias = str | SupportsFloat | date | None
"""
One data point: a string, a number, a date or datetime, or None for a gap.
"""

DataFrame: TypeAlias = "IntoDataFrame"
"""
Any dataframe that narwhals can read, such as pandas, polars or pyarrow.
"""


T = TypeVar("T")
T_co = TypeVar("T_co", covariant=True)


class ArrayObject(Protocol[T_co]):
    """
    This protocol stands in for an array from a library such as numpy, pandas or polars: it has a length, integer indexing and arithmetic.
    """

    def __len__(self) -> int: ...

    def __getitem__(self, index: int, /) -> T_co: ...

    def __mul__(self, other: Never, /) -> object: ...

    def __contains__(self, value: object, /) -> bool: ...


ArrayLike: TypeAlias = ArrayObject[T]
"""
A list, a tuple, or an array from a library such as numpy, pandas or polars.
"""


class TypedArraySpec(TypedDict):
    """
    A numeric array encoded as base64 binary data, which plotly.js decodes
    into a typed array: its dtype (such as "f8" or "i1"), the data, and an
    optional shape.
    """

    dtype: str
    bdata: str
    shape: NotRequired[str | Sequence[int]]


class ImageLike(Protocol):
    """
    A PIL image, or anything else that can be saved in PNG format. Plotly
    converts it to a data URI.
    """

    def save(
        self, fp: IO[bytes], format: str | None = None, **params: object
    ) -> None: ...
