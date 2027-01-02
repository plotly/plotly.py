"""The built-in color palettes are lists of color strings."""

import plotly.colors
import plotly.express as px
import plotly.graph_objects as go

from plotly.types import Color

BRAND: list[Color] = ["#1f77b4", "rgb(255, 127, 14)", "green"]


def pick(palette: list[Color], count: int) -> list[Color]:
    return palette[:count]


def with_highlight(palette: list[Color], highlight: Color) -> list[Color]:
    return [highlight, *palette[1:]]


regions = ["North", "South", "East"]
sales = [120, 90, 150]

bar_colors = pick(plotly.colors.qualitative.Plotly, len(sales))
fig = go.Figure(go.Bar(x=regions, y=sales, marker=dict(color=bar_colors)))
fig.update_traces(
    marker=dict(color=with_highlight(px.colors.qualitative.Set1, "black"))
)

heat_colors = plotly.colors.sequential.Viridis + plotly.colors.sequential.Viridis_r
fig.update_layout(colorway=BRAND + plotly.colors.diverging.RdBu)

darkest: Color = plotly.colors.sequential.Blues[-1]
shouted = [color.upper() for color in plotly.colors.cyclical.Twilight]
earthy = pick(plotly.colors.carto.Burg, 3) + pick(plotly.colors.cmocean.thermal, 3)

invalid_palette_as_int: int = plotly.colors.sequential.Viridis  # type: ignore[assignment]  # ty: ignore[invalid-assignment]
invalid_append_to_color = plotly.colors.sequential.Viridis[0].append("#000")  # type: ignore[attr-defined]  # ty: ignore[missing-attribute]
