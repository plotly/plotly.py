"""Color, Colorscale, Datum, and ArrayLike can annotate a user's own functions."""

from datetime import date, datetime
from decimal import Decimal

import plotly.graph_objects as go

from plotly.types import ArrayLike, Color, Colorscale, Datum


def mean(values: ArrayLike[float]) -> float:
    return sum(values[index] for index in range(len(values))) / len(values)


def line_trace(x: ArrayLike[Datum], y: ArrayLike[float], color: Color) -> go.Scatter:
    return go.Scatter(x=x, y=y, line=dict(color=color))


def heatmap(z: ArrayLike[ArrayLike[float]], colorscale: Colorscale) -> go.Heatmap:
    return go.Heatmap(z=z, colorscale=colorscale)


class FakeDatetimeIndex:
    def __len__(self) -> int:
        return 1

    def __getitem__(self, index: int) -> datetime:
        return datetime(2024, 1, 1)

    def __mul__(self, other: "FakeDatetimeIndex") -> "FakeDatetimeIndex":
        return self

    def __contains__(self, value: object) -> bool:
        return False


months: list[Datum] = [datetime(2024, 1, 1), datetime(2024, 2, 1), None]
revenue = [10.5, 12.0, 9.75]

fig = go.Figure()
fig.add_trace(line_trace(months, revenue, "rgb(255, 0, 0)"))
fig.add_trace(line_trace(("Q1", "Q2", "Q3"), (8.0, 11.5, 10.25), "#00ff00"))
fig.add_trace(line_trace(FakeDatetimeIndex(), revenue, "blue"))
fig.add_trace(line_trace([date(2024, 1, 1)], revenue, "blue"))
fig.add_trace(line_trace([Decimal("1.5")], revenue, "blue"))
fig.add_hline(y=mean(revenue))

grid = [[1.0, 2.0], [3.0, 4.0]]
fig.add_trace(heatmap(grid, "Viridis"))
fig.add_trace(heatmap(grid, ["#440154", "#fde725"]))
fig.add_trace(heatmap(grid, [[0, "#440154"], [1, "#fde725"]]))

invalid_color_as_number = line_trace(months, revenue, 255)  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
invalid_colorscale_as_number = heatmap(grid, 0.5)  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
invalid_mean_of_text = mean("abc")  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
invalid_mean_of_dict = mean({"a": 1.0})  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
invalid_text_as_array = line_trace("abc", revenue, "red")  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
invalid_complex_as_datum = line_trace([1 + 2j], revenue, "red")  # type: ignore[list-item]  # ty: ignore[invalid-argument-type]
invalid_mean_of_range = mean(range(3))  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
