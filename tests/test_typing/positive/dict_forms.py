from __future__ import annotations

from decimal import Decimal
from fractions import Fraction

import plotly.graph_objects as go
from plotly.types import (
    BarDict,
    FigureDict,
    FrameDict,
    LayoutAnnotationDict,
    LayoutDict,
    LayoutXAxisDict,
    ScatterDict,
    ScatterMarkerDict,
    TraceDict,
)


def use(*values: object) -> None:
    assert values


def every_key_is_optional() -> None:
    empty_scatter: ScatterDict = {}
    empty_layout: LayoutDict = {}
    empty_figure: FigureDict = {}
    use(empty_scatter, empty_layout, empty_figure)


def every_key_may_be_none() -> None:
    cleared: ScatterDict = {"marker": None, "name": None, "x": None, "mode": None}
    use(cleared)


def scalar_fields_follow_the_validators() -> None:
    marker: ScatterMarkerDict = {
        "size": 8,
        "opacity": Fraction(1, 2),
        "maxdisplayed": Decimal("10"),
        "symbol": "circle",
    }
    trace: ScatterDict = {
        "name": 1,
        "showlegend": True,
        "orientation": "h",
        "visible": "legendonly",
    }
    use(marker, trace)


def flag_lists_and_subplot_references_are_open_strings() -> None:
    trace: ScatterDict = {"mode": "lines+markers", "xaxis": "x2", "yaxis": "y10"}
    use(trace)


def array_fields_accept_lists_tuples_and_typed_arrays() -> None:
    trace: ScatterDict = {
        "x": [1, 2, 3],
        "y": ("a", "b", "c"),
        "text": ["first", "second"],
        "customdata": {"bdata": "AQID", "dtype": "i1"},
    }
    marker: ScatterMarkerDict = {
        "color": ["red", "#00ff00", "rgb(0, 0, 255)"],
        "size": [4, 8.5, 12],
        "symbol": ["circle", 3],
    }
    numeric_colors: ScatterMarkerDict = {"color": [0.1, 0.5, 0.9]}
    use(trace, marker, numeric_colors)


def info_arrays_accept_lists_and_tuples() -> None:
    from_list: LayoutXAxisDict = {"range": [0, 10]}
    from_tuple: LayoutXAxisDict = {"range": (0, 10)}
    use(from_list, from_tuple)


def compound_fields_accept_dicts_and_instances(marker: go.scatter.Marker) -> None:
    from_dict: ScatterDict = {"marker": {"color": "red", "line": {"width": 2}}}
    from_instance: ScatterDict = {"marker": marker}
    use(from_dict, from_instance)


def titles_accept_text_shorthand() -> None:
    as_text: LayoutDict = {"title": "Sales"}
    as_number: LayoutXAxisDict = {"title": 2020}
    as_dict: LayoutDict = {"title": {"text": "Sales", "font": {"size": 20}}}
    use(as_text, as_number, as_dict)


def layout_carries_keys_contributed_by_traces() -> None:
    layout: LayoutDict = {"barmode": "group", "boxmode": "overlay", "width": 640}
    use(layout)


def array_containers_accept_dicts_and_instances(low: go.layout.Annotation) -> None:
    annotation: LayoutAnnotationDict = {"text": "peak", "x": 3, "showarrow": False}
    layout: LayoutDict = {
        "annotations": [annotation, low],
        "template": "plotly_dark",
    }
    use(layout)


def traces_are_a_tagged_union() -> None:
    bar: BarDict = {"orientation": "h"}
    tagged_bar: TraceDict = {"type": "bar", "orientation": "h"}
    tagged_scatter: TraceDict = {"type": "scatter", "mode": "lines"}
    untagged: TraceDict = {"orientation": "h"}
    use(bar, tagged_bar, tagged_scatter, untagged)


def figures_combine_traces_layout_and_frames(line: go.Scatter) -> None:
    frame: FrameDict = {"name": "f1", "data": [{"type": "bar"}], "layout": {"width": 1}}
    figure: FigureDict = {
        "data": [{"type": "bar", "x": [1, 2]}, line],
        "layout": {"title": {"text": "x"}},
        "frames": [frame],
    }
    use(figure)
