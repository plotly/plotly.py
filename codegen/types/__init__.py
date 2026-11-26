"""
Writes plotly/types/_generated: the named types that plotly.types exports, built from the plotly.js schema.
"""

import os.path as opath
import re
from collections.abc import Callable, Mapping, Sequence

from typing_extensions import TypeAlias

from _plotly_utils.basevalidators import BaseValidator

from codegen.types.graph_object_dicts import (
    SchemaValue,
    SchemaNode,
    annotate_compound,
    build_figure_dict,
    build_trace_dict,
    build_graph_object_dict,
    get_graph_object_dict_name,
)
from codegen.utils import CAVEAT, write_source_py

AttributeMatcher: TypeAlias = Callable[[str, str, Sequence[str]], bool]

# Named types for lists of allowed values that are used throughout the codebase.
# Each entry is a type name and a function that selects the schema attributes it covers.
# Copied by hand from COMMON_TYPE_ANCHORS in plotly.js tasks/generate_schema_types.mjs.
# Nothing keeps the two lists in sync.
COMMON_TYPE_ANCHORS: list[tuple[str, AttributeMatcher]] = [
    (
        "Calendar",
        lambda key, path, values: re.fullmatch(r"[xyz]?calendar", key) is not None,
    ),
    ("Dash", lambda key, path, values: key == "dash"),
    (
        "AxisType",
        lambda key, path, values: key == "type"
        and re.search(r"[xyz]axis\.type$", path) is not None,
    ),
    (
        "XRef",
        lambda key, path, values: key == "xref"
        and len(values) == 2
        and "container" in values,
    ),
    (
        "YRef",
        lambda key, path, values: key == "yref"
        and len(values) == 2
        and "container" in values,
    ),
    (
        "PatternShape",
        lambda key, path, values: key == "shape" and path.endswith(".pattern.shape"),
    ),
    ("TransitionEasing", lambda key, path, values: key == "easing"),
]


def discover_common_types(nodes: Sequence[SchemaNode]) -> dict[str, list[str]]:
    """
    Find the list of allowed values for each type named in COMMON_TYPE_ANCHORS.

    When several attributes match one type, the longest list is used, as in plotly.js.
    """
    candidates: dict[str, list[list[str]]] = {
        name: [] for name, _ in COMMON_TYPE_ANCHORS
    }
    for node in nodes:
        if node.datatype != "enumerated":
            continue
        values = node.node_data["values"]
        assert isinstance(values, list), values
        strings = [value for value in values if isinstance(value, str)]
        if len(strings) != len(values):
            continue
        for name, matches in COMMON_TYPE_ANCHORS:
            if matches(node.plotly_name, node.path_str, strings):
                candidates[name].append(strings)

    found: dict[str, list[str]] = {}
    for name, _ in COMMON_TYPE_ANCHORS:
        if not candidates[name]:
            raise ValueError(
                f"No enumerated schema attribute matches the common type {name!r}"
            )
        found[name] = max(candidates[name], key=len)
    return found


def build_types_py(
    plotly_schema: Mapping[str, Mapping[str, SchemaValue]],
    base_traces_node: SchemaNode,
    all_datatype_nodes: Sequence[SchemaNode],
) -> str:
    """
    Builds the source code in plotly/types/_generated/_vocabulary.py
    """
    common_types = discover_common_types(all_datatype_nodes)
    common_types["TraceType"] = sorted(plotly_schema["traces"])
    trace_classes = sorted(
        node.name_datatype_class for node in base_traces_node.child_compound_datatypes
    )

    aliases = "\n".join(
        f"{name}: TypeAlias = Literal[{', '.join(map(repr, values))}]"
        for name, values in common_types.items()
    )
    return f'''{CAVEAT}\
from __future__ import annotations

from typing import TYPE_CHECKING, Literal

from typing_extensions import TypeAlias

if TYPE_CHECKING:
    from plotly.graph_objs import {", ".join(trace_classes)}

__all__ = {[*common_types, "Trace"]!r}

{aliases}

Trace: TypeAlias = "{" | ".join(trace_classes)}"
'''


def build_graph_object_dicts_py(
    base_traces_node: SchemaNode,
    layout_node: SchemaNode,
    data_validator: BaseValidator,
    compound_nodes: Sequence[SchemaNode],
) -> str:
    """
    Builds the source code in plotly/types/_generated/_graph_object_dicts.py
    """
    trace_nodes = base_traces_node.child_compound_datatypes
    # A frame's data and layout are checked by the validators of a figure's data and layout.
    # These names for them come from DERIVED_CLASSES in plotly/validator_cache.py.
    figure_annotations = {
        "DataValidator": data_validator.type_annotation("Trace | TraceDict"),
        "LayoutValidator": annotate_compound(layout_node),
    }
    trace_types = {
        get_graph_object_dict_name(node): node.name_property for node in trace_nodes
    }
    graph_object_dict_names = sorted(
        get_graph_object_dict_name(node) for node in compound_nodes
    )
    definitions: dict[str, str] = {}
    blocks: list[str] = []
    for node in sorted(compound_nodes, key=get_graph_object_dict_name):
        name = get_graph_object_dict_name(node)
        definition = build_graph_object_dict(
            node, trace_types.get(name), figure_annotations
        )
        _, _, body = definition.partition("\n")
        if body in definitions:
            blocks.append(f"{name}: TypeAlias = {definitions[body]}")
        else:
            definitions[body] = name
            blocks.append(definition)
    graph_object_dicts = "\n\n\n".join(blocks)
    return f"""{CAVEAT}\
from __future__ import annotations

from typing import TYPE_CHECKING, Literal

from typing_extensions import TypeAlias, TypedDict

if TYPE_CHECKING:
    from collections.abc import Sequence
    from typing import Any, SupportsFloat

    from plotly import graph_objs as _go

    from .._common import ArrayLike, Color, Colorscale, Datum, ImageLike
    from ._vocabulary import Trace

__all__ = {["TraceDict", "FigureDict", *graph_object_dict_names]!r}

{build_trace_dict(trace_nodes)}


{graph_object_dicts}


{build_figure_dict(figure_annotations)}
"""


GENERATED_INIT = """\
import importlib as _importlib
import typing as _typing

if _typing.TYPE_CHECKING:
    from ._graph_object_dicts import *  # noqa: F403
    from ._vocabulary import *  # noqa: F403
else:

    def __getattr__(name):
        for module_name in ("._vocabulary", "._graph_object_dicts"):
            module = _importlib.import_module(module_name, __name__)
            if name in module.__all__:
                return getattr(module, name)
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
"""


def write_types_py(
    outdir: str,
    plotly_schema: Mapping[str, Mapping[str, SchemaValue]],
    base_traces_node: SchemaNode,
    layout_node: SchemaNode,
    data_validator: BaseValidator,
    all_datatype_nodes: Sequence[SchemaNode],
    compound_nodes: Sequence[SchemaNode],
) -> None:
    """Write the plotly/types/_generated package"""
    generated_dir = opath.join(outdir, "types", "_generated")
    write_source_py(
        build_types_py(plotly_schema, base_traces_node, all_datatype_nodes),
        opath.join(generated_dir, "_vocabulary.py"),
    )
    write_source_py(
        build_graph_object_dicts_py(
            base_traces_node, layout_node, data_validator, compound_nodes
        ),
        opath.join(generated_dir, "_graph_object_dicts.py"),
    )
    write_source_py(GENERATED_INIT, opath.join(generated_dir, "__init__.py"))
