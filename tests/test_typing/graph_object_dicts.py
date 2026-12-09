"""Traces, layouts, and whole figures written as plain dicts are checked key by key."""

from decimal import Decimal

import plotly.graph_objects as go

from plotly.types import (
    BarDict,
    BarHoverlabelDict,
    FigureDict,
    FrameDict,
    HeatmapDict,
    LayoutAnnotationDict,
    LayoutDict,
    LayoutXAxisDict,
    ScatterDict,
    ScatterHoverlabelFontDict,
    ScatterMarkerDict,
    TraceDict,
)

quarters = ["Q1", "Q2", "Q3"]

marker: ScatterMarkerDict = {
    "color": ["red", "#00ff00", "rgb(0, 0, 255)"],
    "size": [4, 8.5, 12],
    "symbol": ["circle", 3],
    "opacity": Decimal("0.8"),
}
revenue: ScatterDict = {
    "x": quarters,
    "y": (8.0, 11.5, 10.25),
    "name": "Revenue",
    "mode": "lines+markers",
    "marker": marker,
    "visible": "legendonly",
    "xaxis": "x",
    "yaxis": "y2",
}
forecast: ScatterDict = {
    "y": [9.0, 12.0, 11.0],
    "name": 2025,
    "marker": {"color": [0.1, 0.5, 0.9], "line": {"width": 2}},
    "showlegend": False,
}
costs: BarDict = {
    "type": "bar",
    "x": quarters,
    "y": [5, 6, 7],
    "orientation": "v",
    "marker": go.bar.Marker(color="gray"),
}
grid: HeatmapDict = {
    "type": "heatmap",
    "z": [[1, 2, 3], [4, 5, 6]],
    "customdata": [["north", "a"], ["south", "b"]],
}
extra_traces: list[TraceDict] = [
    {"type": "scatter", "mode": "lines", "y": [1, 2, 3]},
    {"type": "bar", "orientation": "h", "x": [3, 2, 1]},
    {"y": [2, 2, 2]},
]

peak: LayoutAnnotationDict = {"text": "peak", "x": 1, "y": 11.5, "showarrow": False}
x_axis: LayoutXAxisDict = {"title": "Quarter", "type": "category", "range": (0, 2)}
layout: LayoutDict = {
    "title": {"text": "Sales", "font": {"size": 20}},
    "barmode": "group",
    "width": 640,
    "xaxis": x_axis,
    "yaxis2": {"title": "Revenue", "overlaying": "y", "side": "right"},
    "annotations": [peak, go.layout.Annotation(text="low", x=0, y=5)],
    "template": "plotly_dark",
}
frame: FrameDict = {"name": "f1", "data": [{"type": "bar"}], "layout": {"width": 640}}
figure: FigureDict = {
    "data": [revenue, forecast, costs, grid, *extra_traces, go.Scatter(y=[1, 2, 3])],
    "layout": layout,
    "frames": [frame],
}
fig = go.Figure(figure)

bar_font = go.bar.hoverlabel.Font(size=12)
scatter_font = go.scatter.hoverlabel.Font(size=12)
bar_hover: BarHoverlabelDict = {"font": bar_font}
scatter_hover_font: ScatterHoverlabelFontDict = {"size": 12, "color": "red"}

hidden_marker: ScatterDict = {"marker": None, "name": None}
empty_figure: FigureDict = {}

invalid_misspelled_key: ScatterMarkerDict = {"colr": "red"}  # type: ignore[typeddict-unknown-key]  # ty: ignore[unknown-typed-dict-constructor-key]
invalid_key_from_other_trace: TraceDict = {"type": "bar", "mode": "lines"}  # type: ignore[misc, assignment]  # ty: ignore[invalid-assignment]
invalid_figure_key: FigureDict = {"layouts": {}}  # type: ignore[typeddict-unknown-key]  # ty: ignore[unknown-typed-dict-constructor-key]
invalid_nested_key: ScatterDict = {"marker": {"colr": "red"}}  # type: ignore[typeddict-item]  # ty: ignore[unknown-typed-dict-constructor-key]
invalid_enum_value: LayoutXAxisDict = {"type": "logarithmic"}  # type: ignore[typeddict-item]  # ty: ignore[invalid-argument-type]
invalid_number_as_bool: ScatterDict = {"showlegend": 1}  # type: ignore[typeddict-item]  # ty: ignore[invalid-argument-type]
invalid_float_as_int: LayoutXAxisDict = {"nticks": 1.5}  # type: ignore[typeddict-item]  # ty: ignore[invalid-argument-type]
invalid_text_as_number: ScatterMarkerDict = {"opacity": "0.5"}  # type: ignore[typeddict-item]  # ty: ignore[invalid-argument-type]
invalid_number_as_color: ScatterDict = {"fillcolor": 1}  # type: ignore[typeddict-item]  # ty: ignore[invalid-argument-type]
invalid_scalar_as_array: ScatterDict = {"x": 1}  # type: ignore[typeddict-item]  # ty: ignore[invalid-argument-type]
invalid_array_elements: ScatterMarkerDict = {"size": ["big", "small"]}  # type: ignore[list-item]  # ty: ignore[invalid-argument-type]
invalid_number_as_dict: ScatterDict = {"marker": 5}  # type: ignore[typeddict-item]  # ty: ignore[invalid-argument-type]
invalid_line_dash: ScatterDict = {"line": {"dash": "wavy"}}  # type: ignore[typeddict-item]  # ty: ignore[invalid-argument-type]
invalid_object_from_other_trace: BarHoverlabelDict = {"font": scatter_font}  # type: ignore[typeddict-item]  # ty: ignore[invalid-argument-type]
invalid_nested_object_from_other_trace: BarDict = {"hoverlabel": {"font": scatter_font}}  # type: ignore[typeddict-item]  # ty: ignore[invalid-argument-type]
invalid_key_in_shared_dict: ScatterHoverlabelFontDict = {"sizee": 12}  # type: ignore[typeddict-unknown-key]  # ty: ignore[unknown-typed-dict-constructor-key]
invalid_key_in_numbered_axis: LayoutDict = {"yaxis2": {"titel": "Revenue"}}  # type: ignore[typeddict-item]  # ty: ignore[unknown-typed-dict-constructor-key]
