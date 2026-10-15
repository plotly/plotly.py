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

T_co = TypeVar("T_co", covariant=True)

Color: TypeAlias = str

Colorscale: TypeAlias = "str | Sequence[Color] | Sequence[Sequence[float | Color]]"

Datum: TypeAlias = "str | float | datetime | None"

DataFrame: TypeAlias = "IntoDataFrame"


class ArrayLike(Protocol[T_co]):
    def __len__(self) -> int: ...

    def __getitem__(self, index: int, /) -> T_co: ...
