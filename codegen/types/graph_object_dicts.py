"""
Builds the graph object dicts: one TypedDict per plotly graph object class, describing the keys and values a plain dict may hold in its place.

For example, go.scatter.selected.Marker produces:

    class ScatterSelectedMarkerDict(TypedDict, total=False):
        color: Color | None
        opacity: SupportsFloat | None
        size: SupportsFloat | None

A type checker then accepts {"color": "red", "size": 8} and rejects {"colour": "red"}.
"""

from __future__ import annotations

import ast
import keyword
from collections.abc import Callable, Mapping, Sequence
from typing import Protocol

from typing_extensions import TypeAlias

SchemaValue: TypeAlias = (
    "str | int | float | bool | None | list[SchemaValue] | dict[str, SchemaValue]"
)
Params: TypeAlias = Mapping[str, SchemaValue]

# A function that takes one attribute's settings from the schema and returns its type annotation as text.
# For example, annotate_enumerated({"values": ["v", "h"]}) returns "Literal['v', 'h']".
TypeAnnotator: TypeAlias = Callable[[Params], str]


class Validator(Protocol):
    """The plotly.py class that checks an attribute's value at runtime."""

    def type_annotation(self, schema_annotation: str) -> str: ...


class SchemaNode(Protocol):
    """The parts of a PlotlyNode (codegen/utils.py) that the type generators read."""

    @property
    def plotly_name(self) -> str: ...
    @property
    def name_property(self) -> str: ...
    @property
    def name_datatype_class(self) -> str: ...
    @property
    def datatype(self) -> str: ...
    @property
    def node_data(self) -> dict[str, SchemaValue]: ...
    @property
    def path_str(self) -> str: ...
    @property
    def parent_path_parts(self) -> tuple[str, ...]: ...
    @property
    def parent(self) -> SchemaNode | None: ...
    @property
    def is_array(self) -> bool: ...
    @property
    def is_array_element(self) -> bool: ...
    @property
    def is_compound(self) -> bool: ...
    @property
    def child_datatypes(self) -> Sequence[SchemaNode]: ...
    @property
    def child_compound_datatypes(self) -> Sequence[SchemaNode]: ...
    @property
    def name_base_validator(self) -> str: ...

    def get_validator_params(self) -> dict[str, str]: ...

    def get_validator_instance(self) -> Validator | None: ...


# Attributes whose type is looser than the schema on purpose.
# The schema lists 486 values for marker.symbol, so it is typed as any string or number, as in plotly.js.
ELEMENT_OVERRIDES = {"marker.symbol": "str | float"}


def is_regex(value: SchemaValue) -> bool:
    return isinstance(value, str) and len(value) > 1 and value[0] == value[-1] == "/"


def format_literal(values: Sequence[SchemaValue]) -> str:
    return f"Literal[{', '.join(map(repr, values))}]"


def join_union(*members: str) -> str:
    return " | ".join(member for member in members if member)


def parenthesise(type_expression: str) -> str:
    return f"({type_expression})" if "|" in type_expression else type_expression


def get_values(params: Params, key: str) -> list[SchemaValue]:
    values = params.get(key, [])
    assert isinstance(values, list), (key, values)
    return values


def format_extras_literal(params: Params) -> str:
    extras = get_values(params, "extras")
    return format_literal(extras) if extras else ""


def annotate_enumerated(params: Params) -> str:
    values = get_values(params, "values")
    named = [value for value in values if not is_regex(value)]
    has_regex = len(named) != len(values)
    return join_union(
        format_literal(named) if named else "", "str" if has_regex else ""
    )


def annotate_string(params: Params) -> str:
    if get_values(params, "values"):
        return format_literal(get_values(params, "values"))
    return "str" if params.get("strict") else "str | float"


def annotate_flaglist(params: Params) -> str:
    flags = get_values(params, "flags") + get_values(params, "extras")
    return join_union(format_literal(flags), "str")


def annotate_color(params: Params) -> str:
    return join_union("Color", "SupportsFloat" if "colorscale_path" in params else "")


def annotate_info_array(params: Params) -> str:
    items = params["items"]
    specs = items if isinstance(items, list) else [items]
    elements: list[str] = []
    for spec in specs:
        assert isinstance(spec, dict), spec
        valtype = spec["valType"]
        assert isinstance(valtype, str), valtype
        elements.append(SCALAR_ANNOTATORS[valtype](spec))
    one_dimension = f"ArrayLike[{parenthesise(join_union(*dict.fromkeys(elements)))}]"
    dimensions = params.get("dimensions")
    if dimensions == 2:
        return f"ArrayLike[{one_dimension}]"
    if dimensions == "1-2":
        return join_union(one_dimension, f"ArrayLike[{one_dimension}]")
    return one_dimension


SCALAR_ANNOTATORS: dict[str, TypeAnnotator] = {
    "boolean": lambda params: "bool",
    "integer": lambda params: join_union("int", format_extras_literal(params)),
    "number": lambda params: join_union("SupportsFloat", format_extras_literal(params)),
    "angle": lambda params: join_union("SupportsFloat", format_extras_literal(params)),
    "string": annotate_string,
    "enumerated": annotate_enumerated,
    "flaglist": annotate_flaglist,
    "color": annotate_color,
    "subplotid": lambda params: "str",
    "any": lambda params: "Any",
}

ARRAY_ANNOTATORS: dict[str, TypeAnnotator] = {
    "colorlist": lambda params: "ArrayLike[Color]",
    "colorscale": lambda params: "Colorscale",
    "data_array": lambda params: "ArrayLike[Datum] | ArrayLike[ArrayLike[Datum]]",
    "info_array": annotate_info_array,
}


def get_validator_name(node: SchemaNode) -> str:
    return node.name_base_validator.split(".")[-1]


def get_class_reference(node: SchemaNode) -> str:
    return ".".join(("_go", *node.parent_path_parts, node.name_datatype_class))


def get_graph_object_dict_name(node: SchemaNode) -> str:
    ancestors: list[SchemaNode] = []
    current: SchemaNode | None = node
    while current is not None and current.plotly_name:
        ancestors.append(current)
        current = current.parent
    classes = [a.name_datatype_class for a in reversed(ancestors) if not a.is_array]
    return "".join(classes) + "Dict"


def annotate_with_validator(node: SchemaNode, schema_annotation: str) -> str:
    validator = node.get_validator_instance()
    assert validator is not None, node.path_str
    return validator.type_annotation(schema_annotation)


def annotate_compound(node: SchemaNode) -> str:
    return annotate_with_validator(
        node, f"{get_class_reference(node)} | {get_graph_object_dict_name(node)}"
    )


def wrap_in_array(element: str) -> str:
    return f"{element} | ArrayLike[{parenthesise(element)}]"


def parse_validator_params(node: SchemaNode) -> dict[str, SchemaValue]:
    params: dict[str, SchemaValue] = {}
    for key, text in node.get_validator_params().items():
        params[key] = ast.literal_eval(text)
    return params


def annotate_leaf(node: SchemaNode, figure_annotations: Mapping[str, str]) -> str:
    validator = get_validator_name(node)
    if validator in figure_annotations:
        return figure_annotations[validator]
    params = parse_validator_params(node)
    if node.datatype in ARRAY_ANNOTATORS:
        return annotate_with_validator(node, ARRAY_ANNOTATORS[node.datatype](params))
    override = next(
        (
            t
            for suffix, t in ELEMENT_OVERRIDES.items()
            if node.path_str.endswith(suffix)
        ),
        None,
    )
    element = override or SCALAR_ANNOTATORS[node.datatype](params)
    if params.get("array_ok") and node.datatype != "any":
        element = wrap_in_array(element)
    return annotate_with_validator(node, element)


def annotate_field(node: SchemaNode, figure_annotations: Mapping[str, str]) -> str:
    if node.is_array_element:
        return f"Sequence[{annotate_compound(node)}] | None"
    if node.is_compound:
        return f"{annotate_compound(node)} | None"
    kind = annotate_leaf(node, figure_annotations)
    return kind if node.datatype == "any" else f"{kind} | None"


def build_field_line(node: SchemaNode, figure_annotations: Mapping[str, str]) -> str:
    name = node.name_property
    assert name.isidentifier() and not keyword.iskeyword(name), name
    return f"    {name}: {annotate_field(node, figure_annotations)}"


# A layout key such as xaxis can be repeated as xaxis2, xaxis3, and so on without limit.
# Keys up to this number are listed, and higher ones are covered by `extra_items`, which mypy does not support yet (python/mypy#18176).
LAST_LISTED_NUMBERED_KEY = 5


def build_graph_object_dict(
    node: SchemaNode, trace_type: str | None, figure_annotations: Mapping[str, str]
) -> str:
    children = sorted(node.child_datatypes, key=lambda child: child.name_property)
    numbered = [child for child in children if child.node_data.get("_isSubplotObj")]
    lines = [build_field_line(child, figure_annotations) for child in children]
    lines += [
        f"    {child.name_property}{number}: {annotate_field(child, figure_annotations)}"
        for child in numbered
        for number in range(2, LAST_LISTED_NUMBERED_KEY + 1)
    ]
    lines.sort()
    if trace_type is not None:
        lines.insert(0, f'    type: Literal["{trace_type}"]')
    extra_items = join_union(
        *dict.fromkeys(
            member
            for child in numbered
            for member in annotate_field(child, figure_annotations).split(" | ")
        )
    )
    options = f', extra_items="{extra_items}"' if numbered else ""
    header = (
        f"class {get_graph_object_dict_name(node)}(TypedDict, total=False{options}):"
    )
    return "\n".join([header, *(lines or ["    pass"])])


def build_trace_dict(trace_nodes: Sequence[SchemaNode]) -> str:
    names = sorted(get_graph_object_dict_name(node) for node in trace_nodes)
    return f'TraceDict: TypeAlias = "{" | ".join(names)}"'


def build_figure_dict(figure_annotations: Mapping[str, str]) -> str:
    return f"""\
class FigureDict(TypedDict, total=False):
    data: {figure_annotations["DataValidator"]} | None
    layout: {figure_annotations["LayoutValidator"]} | None
    frames: Sequence[_go.Frame | FrameDict] | None"""
