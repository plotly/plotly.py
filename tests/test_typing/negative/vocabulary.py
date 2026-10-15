from __future__ import annotations

from ..positive.vocabulary import color, colorscale, datum, first


def color_rejects_non_strings() -> None:
    color(1)  # expect-error
    color(None)  # expect-error


def datum_rejects_bytes_and_containers() -> None:
    datum(b"a")  # expect-error
    datum([1])  # expect-error


def colorscale_rejects_scalars_and_mappings() -> None:
    colorscale(0.5)  # expect-error
    colorscale(None)  # expect-error
    colorscale({"a": "#fff"})  # expect-error


def array_like_rejects_strings_sets_and_scalars() -> None:
    first("abc")  # expect-error
    first({1.0, 2.0})  # expect-error
    first(1.0)  # expect-error
