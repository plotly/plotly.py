from __future__ import annotations

import plotly.graph_objects as go
from typing_extensions import assert_type

from plotly.types import AxisType, Calendar, Dash, Trace, TraceType


def axis_type(value: AxisType) -> AxisType:
    return value


def calendar(value: Calendar) -> Calendar:
    return value


def dash(value: Dash) -> Dash:
    return value


def trace_type(value: TraceType) -> TraceType:
    return value


def trace(value: Trace) -> Trace:
    return value


def literal_forms() -> None:
    axis_type("log")
    axis_type("-")
    calendar("gregorian")
    dash("dashdot")
    trace_type("scatter")
    trace_type("scattermap")


def traces_narrow_with_isinstance(value: Trace) -> None:
    if isinstance(value, go.Scatter):
        assert_type(value, go.Scatter)
    elif isinstance(value, go.Bar):
        assert_type(value, go.Bar)
