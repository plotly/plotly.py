"""Figures and graph objects are typed when they are read, updated, chained, and turned into dicts."""

import plotly.graph_objects as go

from plotly.types import FigureDict, Trace

fig = go.Figure(go.Scatter(y=[1, 2, 3]))

traces: tuple[Trace, ...] = fig.data
same_traces: tuple[Trace, ...] = fig["data"]
first = fig.data[0]
if isinstance(first, go.Scatter):
    scatter: go.Scatter = first

layout_object: go.Layout = fig.layout
frame_objects: tuple[go.Frame, ...] = fig.frames
same_layout_object: go.Layout = fig["layout"]
same_frame_objects: tuple[go.Frame, ...] = fig["frames"]

as_dict: FigureDict = fig.to_plotly_json()
also_as_dict: FigureDict = fig.to_dict()

fig["layout.title.text"] = "Sales"
fig[("layout", "title", "text")] = "Sales"
fig.layout["title"] = {"text": "Sales"}
x_axis_title = fig["layout.xaxis.title"]
has_data: bool = "data" in fig
has_x_axis: bool = ("layout", "xaxis") in fig
top_level_keys: list[str] = list(fig)

chained: go.Figure = (
    fig.add_trace(go.Scatter(y=[3, 2, 1]))
    .add_trace({"type": "bar", "orientation": "h"})
    .update({"layout": {"title": "Sales"}})
)
line: go.Scatter = go.Scatter().update(x=[1, 2, 3])

grid = go.Figure().set_subplots(rows=1, cols=2)
styled: go.Figure = grid.update_traces(
    marker_color="red", selector={"type": "scatter"}, row=1, col=1
).for_each_trace(lambda trace: None, selector="scatter")
placed: go.Figure = grid.add_trace(go.Scatter(y=[1, 2]), row=1, col="all")
cell = grid.get_subplot(1, 1)

with fig.batch_update():
    fig["layout.title.text"] = "Revenue"

first.on_change(print, "x", append=True)

invalid_traces_as_list: list[Trace] = fig.data  # type: ignore[assignment]  # ty: ignore[invalid-assignment]
invalid_dict_as_text: str = fig.to_plotly_json()  # type: ignore[assignment]  # ty: ignore[invalid-assignment]
invalid_chain_result: go.Scatter = fig.add_trace(line)  # type: ignore[assignment]  # ty: ignore[invalid-assignment]
invalid_layout_as_text: str = fig.layout  # type: ignore[assignment]  # ty: ignore[invalid-assignment]
invalid_frames_as_list: list[go.Frame] = fig.frames  # type: ignore[assignment]  # ty: ignore[invalid-assignment]
invalid_layout_item_as_text: str = fig["layout"]  # type: ignore[assignment]  # ty: ignore[invalid-assignment]
invalid_frames_item_as_list: list[go.Frame] = fig["frames"]  # type: ignore[assignment]  # ty: ignore[invalid-assignment]
invalid_subplot_row_as_text = grid.get_subplot("1", 1)  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
invalid_selection_row_as_text = grid.select_traces(row="1")  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
invalid_pop_key_as_number = fig.pop(5)  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
invalid_on_change_keyword = first.on_change(print, "x", apend=True)  # type: ignore[call-arg]  # ty: ignore[unknown-argument]
