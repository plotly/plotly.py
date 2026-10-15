from __future__ import annotations

import plotly.colors
import plotly.express as px
from typing_extensions import assert_type

from plotly.types import Color


def palettes_are_lists_of_colors() -> None:
    assert_type(plotly.colors.sequential.Viridis, list[Color])
    assert_type(plotly.colors.sequential.Viridis_r, list[Color])
    assert_type(plotly.colors.diverging.RdBu, list[Color])
    assert_type(plotly.colors.cyclical.Twilight, list[Color])
    assert_type(plotly.colors.qualitative.Plotly, list[Color])
    assert_type(plotly.colors.colorbrewer.Blues, list[Color])
    assert_type(plotly.colors.carto.Burg, list[Color])
    assert_type(plotly.colors.cmocean.thermal, list[Color])
    assert_type(plotly.colors.plotlyjs.Viridis, list[Color])


def aggregated_palettes_are_re_exported() -> None:
    assert_type(plotly.colors.sequential.Blues, list[Color])
    assert_type(plotly.colors.sequential.thermal, list[Color])
    assert_type(plotly.colors.diverging.balance, list[Color])
    assert_type(plotly.colors.diverging.Picnic, list[Color])
    assert_type(plotly.colors.qualitative.Set1, list[Color])
    assert_type(plotly.colors.qualitative.Antique, list[Color])


def express_exposes_the_same_palettes() -> None:
    assert_type(px.colors.sequential.Viridis, list[Color])
    assert_type(px.colors.diverging.RdBu, list[Color])
    assert_type(px.colors.qualitative.Plotly, list[Color])
