"""Figures built from plain dicts, lists, and primitives report no type errors.

A dict written inline is understood as a TypedDict when the parameter expects one.
See PEP 589, section "Using TypedDict Types": https://peps.python.org/pep-0589/
"""

import json

import plotly.graph_objects as go

trace = {"type": "bar", "x": ["a", "b"], "y": [1, 2], "marker": {"color": "red"}}
other_trace = {"type": "scatter", "mode": "lines", "y": [3, 2, 1]}
layout = {"title": {"text": "Sales"}, "barmode": "group", "xaxis": {"type": "category"}}
frame = {"name": "f1", "data": [{"type": "bar"}], "layout": {"width": 640}}
figure = {"data": [trace, other_trace], "layout": layout, "frames": [frame]}
loaded = json.loads('{"data": [{"type": "bar", "y": [1, 2]}]}')

built = go.Figure(figure)
assembled = go.Figure(
    data=[
        {"type": "bar", "x": ["a", "b"], "y": [1, 2], "marker": {"color": "red"}},
        {"type": "scatter", "mode": "lines", "y": [3, 2, 1]},
    ],
    layout=layout,
    frames=[frame],
)
from_json = go.Figure(loaded)

built.add_trace(
    {"type": "bar", "x": ["a", "b"], "y": [1, 2], "marker": {"color": "red"}}
)
built.add_traces(
    [
        {"type": "bar", "x": ["a", "b"], "y": [1, 2], "marker": {"color": "red"}},
        {"type": "scatter", "mode": "lines", "y": [3, 2, 1]},
    ]
)
built.update({"layout": {"title": {"text": "Revenue"}}})
go.Figure().update({"data": [{"type": "bar", "y": [1, 2]}], "layout": {"width": 640}})
built.update_layout({"title": {"text": "Sales"}, "barmode": "group"})
built.update_traces({"marker": {"color": "blue"}})
built["layout"] = layout
built["layout.title"] = {"text": "Costs"}
built.layout.update({"title": {"text": "Sales"}, "barmode": "group"})
go.Scatter().update({"type": "scatter", "mode": "lines", "y": [3, 2, 1]})

as_dict = built.to_dict()
rebuilt = go.Figure(as_dict)

invalid_unknown_key = go.Scatter().update({"banana": "yellow"})  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type, unknown-typed-dict-constructor-key]
invalid_text_as_number = go.Scatter().update({"opacity": "very transparent"})  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
