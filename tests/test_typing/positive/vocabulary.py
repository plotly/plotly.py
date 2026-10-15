from __future__ import annotations

from datetime import datetime

from typing_extensions import assert_type

from plotly.types import ArrayLike, Color, Colorscale, Datum


def color(value: Color) -> Color:
    return value


def datum(value: Datum) -> Datum:
    return value


def colorscale(value: Colorscale) -> Colorscale:
    return value


def first(values: ArrayLike[float]) -> float:
    return values[0]


def color_forms() -> None:
    color("red")
    color("#ff0000")
    color("rgb(255, 0, 0)")


def datum_forms() -> None:
    datum("a")
    datum(1)
    datum(1.5)
    datum(datetime(2020, 1, 1))
    datum(None)


def colorscale_forms() -> None:
    colorscale("Viridis")
    colorscale(["#440154", "#fde725"])
    colorscale([[0, "#440154"], [1, "#fde725"]])
    colorscale([(0.0, "#440154"), (1.0, "#fde725")])


def array_like_forms() -> None:
    assert_type(first([1.0, 2.0]), float)
    assert_type(first((1, 2)), float)
    assert_type(first(range(3)), float)
