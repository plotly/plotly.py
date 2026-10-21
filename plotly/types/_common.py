"""
Hand-written type vocabulary shared by every annotated module.

Each alias names a concept the runtime validators in
``_plotly_utils.basevalidators`` already accept, so annotations built from
them describe what the library does rather than a stricter parallel rule.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Protocol, TypeVar

from typing_extensions import TypeAlias

if TYPE_CHECKING:
    from collections.abc import Sequence
    from datetime import datetime

    from narwhals.typing import IntoDataFrame

Color: TypeAlias = str
"""
A CSS colour string: a hex code, a named colour, or a function such as rgb(),
hsl(), hwb(), lab(), lch() or var(--name).

Invalid colours are rejected at runtime, rather than by the type checker.
"""

Colorscale: TypeAlias = "str | Sequence[Color] | Sequence[Sequence[float | Color]]"
"""
A way to map numbers to colours. Any one of:

- a built-in name such as "Viridis"; append _r to reverse it ("Viridis_r")
- a list of colours, spread evenly: ["red", "white", "blue"]
- a list of [position, colour] pairs with positions from 0 to 1:
  [[0, "red"], [0.5, "white"], [1, "blue"]]
"""

Datum: TypeAlias = "str | float | datetime | None"
"""
One data point: a string, a number, a datetime, or None for a gap.
"""

DataFrame: TypeAlias = "IntoDataFrame"
"""
Any dataframe that narwhals can read, such as pandas, polars or pyarrow.
"""


T_co = TypeVar("T_co", covariant=True)


class ArrayLike(Protocol[T_co]):
    """
    Anything with a length and integer indexing: a list, a tuple, a numpy
    array or a pandas Series.

    A plain Sequence rejects numpy arrays and pandas Series in both type
    checkers, so this protocol stands in for it without importing numpy.
    """

    def __len__(self) -> int: ...

    def __getitem__(self, index: int, /) -> T_co: ...
