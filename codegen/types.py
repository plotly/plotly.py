import os.path as opath
import re

from codegen.utils import write_init_py, write_source_py


# Ported from COMMON_TYPE_ANCHORS in plotly.js tasks/generate_schema_types.mjs.
# Each anchor names an enumerated attribute whose value set repeats across the
# schema; the largest matching value set becomes the alias body, and a missing
# match fails code generation rather than silently dropping the alias.
COMMON_TYPE_ANCHORS = [
    ("Calendar", lambda key, path, values: re.fullmatch(r"[xyz]?calendar", key)),
    ("Dash", lambda key, path, values: key == "dash"),
    (
        "AxisType",
        lambda key, path, values: key == "type"
        and re.search(r"[xyz]axis\.type$", path),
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


def discover_common_types(nodes):
    """
    Map each common type name to the largest enumerated value set matching
    its anchor among the given schema nodes
    """
    candidates = {name: [] for name, _ in COMMON_TYPE_ANCHORS}
    for node in nodes:
        if node.datatype != "enumerated":
            continue
        values = node.node_data["values"]
        if not all(isinstance(value, str) for value in values):
            continue
        for name, matches in COMMON_TYPE_ANCHORS:
            if matches(node.plotly_name, node.path_str, values):
                candidates[name].append(list(values))

    found = {}
    for name, _ in COMMON_TYPE_ANCHORS:
        if not candidates[name]:
            raise ValueError(
                f"No enumerated schema attribute matches the common type {name!r}"
            )
        found[name] = max(candidates[name], key=len)
    return found


def build_types_py(plotly_schema, base_traces_node, all_datatype_nodes):
    """
    Build the source of plotly/types/_generated/_vocabulary.py: the common enum aliases,
    the trace type names, and the union of trace classes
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
    return f'''\
#                   --- THIS FILE IS AUTO-GENERATED ---
# Modifications will be overwitten the next time code generation run.

from __future__ import annotations

from typing import TYPE_CHECKING, Literal

from typing_extensions import TypeAlias

if TYPE_CHECKING:
    from plotly.graph_objs import {", ".join(trace_classes)}

{aliases}

Trace: TypeAlias = "{" | ".join(trace_classes)}"
'''


def write_types_py(outdir, plotly_schema, base_traces_node, all_datatype_nodes):
    """Write the plotly/types/_generated package"""
    types_dir = opath.join(outdir, "types")
    write_source_py(
        build_types_py(plotly_schema, base_traces_node, all_datatype_nodes),
        opath.join(types_dir, "_generated", "_vocabulary.py"),
    )
    names = [name for name, _ in COMMON_TYPE_ANCHORS] + ["TraceType", "Trace"]
    write_init_py(
        types_dir,
        ("_generated",),
        rel_classes=[f"._vocabulary.{name}" for name in names],
    )
