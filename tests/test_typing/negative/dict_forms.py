from __future__ import annotations

from plotly.types import (
    BarMarkerDict,
    FigureDict,
    LayoutXAxisDict,
    ScatterDict,
    ScatterMarkerDict,
    TraceDict,
)


def unknown_keys_are_rejected() -> None:
    misspelled: ScatterMarkerDict = {"colr": "red"}  # expect-error
    wrong_trace: BarMarkerDict = {"gradient": {"type": "radial"}}  # expect-error
    wrong_figure: FigureDict = {"layouts": {}}  # expect-error
    assert misspelled and wrong_trace and wrong_figure


def enumerated_fields_reject_unlisted_values() -> None:
    trace: ScatterDict = {"orientation": "up"}  # expect-error
    axis: LayoutXAxisDict = {"type": "logarithmic"}  # expect-error
    assert trace and axis


def scalar_fields_reject_wrong_kinds() -> None:
    flag: ScatterDict = {"showlegend": 1}  # expect-error
    whole: LayoutXAxisDict = {"nticks": 1.5}  # expect-error
    text: ScatterDict = {"name": ["a", "b"]}  # expect-error
    number: ScatterMarkerDict = {"opacity": "0.5"}  # expect-error
    colour: ScatterDict = {"fillcolor": 1}  # expect-error
    assert flag and whole and text and number and colour


def arrays_reject_scalars_and_wrong_elements() -> None:
    scalar: ScatterDict = {"x": 1}  # expect-error
    sizes: ScatterMarkerDict = {"size": ["big", "small"]}  # expect-error
    span: LayoutXAxisDict = {"range": 5}  # expect-error
    assert scalar and sizes and span


def compound_fields_reject_other_shapes() -> None:
    marker: ScatterDict = {"marker": 5}  # expect-error
    nested: ScatterDict = {"marker": {"colr": "red"}}  # expect-error
    assert marker and nested


def tagged_traces_reject_keys_of_other_traces() -> None:
    trace: TraceDict = {"type": "bar", "mode": "lines"}  # expect-error
    assert trace
