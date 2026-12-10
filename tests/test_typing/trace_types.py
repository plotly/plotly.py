"""TraceType, Trace, AxisType, Calendar, and Dash can annotate a user's own functions."""

import plotly.graph_objects as go

from plotly.types import AxisType, Calendar, Dash, Trace, TraceType


def make_trace(kind: TraceType, values: list[float]) -> Trace:
    if kind == "bar":
        return go.Bar(y=values)
    return go.Scatter(y=values)


def describe(trace: Trace) -> str:
    return f"a {trace.type} trace"


def style_x_axis(
    fig: go.Figure, axis_type: AxisType, calendar: Calendar, grid_dash: Dash
) -> go.Figure:
    fig.update_xaxes(type=axis_type, calendar=calendar, griddash=grid_dash)
    return fig


traces: list[Trace] = [make_trace("scatter", [1, 2, 3]), make_trace("bar", [3, 2, 1])]
fig = go.Figure(traces)
style_x_axis(fig, "log", "gregorian", "dashdot")
summary = ", ".join(describe(trace) for trace in traces)

invalid_trace_type = make_trace("scattr", [1, 2, 3])  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
invalid_axis_type = style_x_axis(fig, "logarithmic", "gregorian", "dashdot")  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
invalid_trace_as_text = describe("scatter")  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
