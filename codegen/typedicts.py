from __future__ import annotations

import ast
import keyword
from collections.abc import Callable, Mapping, Sequence
from typing import Protocol

from typing_extensions import TypeAlias

JsonValue: TypeAlias = (
    "str | int | float | bool | None | list[JsonValue] | dict[str, JsonValue]"
)
Params: TypeAlias = "Mapping[str, JsonValue]"
Strategy: TypeAlias = "Callable[[Params], str]"


class SchemaNode(Protocol):
    @property
    def plotly_name(self) -> str: ...
    @property
    def name_property(self) -> str: ...
    @property
    def name_datatype_class(self) -> str: ...
    @property
    def datatype(self) -> str: ...
    @property
    def node_data(self) -> dict[str, JsonValue]: ...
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


# Pattern: Strategy. Each runtime validator class gets one function that
# renders the inputs that validator accepts as a type expression, so a dict
# form describes exactly what the runtime accepts.

# Deliberate imprecisions, keyed by the end of a property path. Marker symbols
# are an open string or number, as in plotly.js, rather than a union of their
# 486 listed spellings.
ELEMENT_OVERRIDES = {"marker.symbol": "str | float"}


def is_regex(value: JsonValue) -> bool:
    return isinstance(value, str) and len(value) > 1 and value[0] == value[-1] == "/"


def literal(values: Sequence[JsonValue]) -> str:
    return f"Literal[{', '.join(map(repr, values))}]"


def union(*members: str) -> str:
    return " | ".join(member for member in members if member)


def parenthesised(type_expression: str) -> str:
    return f"({type_expression})" if "|" in type_expression else type_expression


def values_of(params: Params, key: str) -> list[JsonValue]:
    values = params.get(key, [])
    assert isinstance(values, list), (key, values)
    return values


def extras_literal(params: Params) -> str:
    extras = values_of(params, "extras")
    return literal(extras) if extras else ""


def enumerated(params: Params) -> str:
    values = values_of(params, "values")
    named = [value for value in values if not is_regex(value)]
    has_regex = len(named) != len(values)
    return union(literal(named) if named else "", "str" if has_regex else "")


def dash(params: Params) -> str:
    return union(literal(values_of(params, "values")), "str")


def string(params: Params) -> str:
    if values_of(params, "values"):
        return literal(values_of(params, "values"))
    return "str" if params.get("strict") else "str | float"


def flaglist(params: Params) -> str:
    flags = values_of(params, "flags") + values_of(params, "extras")
    return union(literal(flags), "str")


def color(params: Params) -> str:
    return union("Color", "SupportsFloat" if "colorscale_path" in params else "")


def info_array(params: Params) -> str:
    items = params["items"]
    specs = items if isinstance(items, list) else [items]
    elements: list[str] = []
    for spec in specs:
        assert isinstance(spec, dict), spec
        valtype = spec["valType"]
        assert isinstance(valtype, str), valtype
        elements.append(ELEMENT[valtype](spec))
    one_dimension = f"ArrayLike[{parenthesised(union(*dict.fromkeys(elements)))}]"
    dimensions = params.get("dimensions")
    if dimensions == 2:
        return f"ArrayLike[{one_dimension}]"
    if dimensions == "1-2":
        return union(one_dimension, f"ArrayLike[{one_dimension}]")
    return one_dimension


ELEMENT: dict[str, Strategy] = {
    "boolean": lambda params: "bool",
    "integer": lambda params: union("int", extras_literal(params)),
    "number": lambda params: union("SupportsFloat", extras_literal(params)),
    "angle": lambda params: union("SupportsFloat", extras_literal(params)),
    "string": string,
    "enumerated": enumerated,
    "flaglist": flaglist,
    "color": color,
    "subplotid": lambda params: "str",
    "any": lambda params: "Any",
}

WHOLE: dict[str, Strategy] = {
    "colorlist": lambda params: "ArrayLike[Color]",
    "colorscale": lambda params: "Colorscale",
    "data_array": lambda params: "ArrayLike[Datum] | TypedArraySpec",
    "info_array": info_array,
}

VALIDATOR_ELEMENT: dict[str, Strategy] = {"DashValidator": dash}

VALIDATOR_TYPE = {
    "ImageUriValidator": "str | ImageLike",
    "DataValidator": "Sequence[Trace | TraceDict]",
    "LayoutValidator": "_go.Layout | LayoutDict",
}

COMPOUND_SHORTHAND = {
    "TitleValidator": " | str | float",
    "BaseTemplateValidator": " | str",
}


def validator_name(node: SchemaNode) -> str:
    return node.name_base_validator.split(".")[-1]


def class_reference(node: SchemaNode) -> str:
    return ".".join(("_go", *node.parent_path_parts, node.name_datatype_class))


def dict_name(node: SchemaNode) -> str:
    ancestors: list[SchemaNode] = []
    current: SchemaNode | None = node
    while current is not None and current.plotly_name:
        ancestors.append(current)
        current = current.parent
    classes = [a.name_datatype_class for a in reversed(ancestors) if not a.is_array]
    return "".join(classes) + "Dict"


def compound_type(node: SchemaNode) -> str:
    shorthand = COMPOUND_SHORTHAND.get(validator_name(node), "")
    return f"{class_reference(node)} | {dict_name(node)}{shorthand}"


def array_wrapped(element: str) -> str:
    return f"{element} | ArrayLike[{parenthesised(element)}] | TypedArraySpec"


def validator_params(node: SchemaNode) -> dict[str, JsonValue]:
    params: dict[str, JsonValue] = {}
    for key, text in node.get_validator_params().items():
        params[key] = ast.literal_eval(text)
    return params


def leaf_type(node: SchemaNode) -> str:
    validator = validator_name(node)
    if validator in VALIDATOR_TYPE:
        return VALIDATOR_TYPE[validator]
    params = validator_params(node)
    if node.datatype in WHOLE:
        return WHOLE[node.datatype](params)
    override = next(
        (
            t
            for suffix, t in ELEMENT_OVERRIDES.items()
            if node.path_str.endswith(suffix)
        ),
        None,
    )
    strategy = VALIDATOR_ELEMENT.get(validator, ELEMENT[node.datatype])
    element = override or strategy(params)
    if params.get("array_ok") and node.datatype != "any":
        return array_wrapped(element)
    return element


def field_type(node: SchemaNode) -> str:
    if node.is_array_element:
        return f"Sequence[{compound_type(node)}] | None"
    if node.is_compound:
        return f"{compound_type(node)} | None"
    kind = leaf_type(node)
    return kind if node.datatype == "any" else f"{kind} | None"


def field_line(node: SchemaNode) -> str:
    name = node.name_property
    assert name.isidentifier() and not keyword.iskeyword(name), name
    return f"    {name}: {field_type(node)}"


def build_typeddict(node: SchemaNode, trace_type: str | None) -> str:
    children = sorted(node.child_datatypes, key=lambda child: child.name_property)
    lines = [field_line(child) for child in children]
    if trace_type is not None:
        lines.insert(0, f'    type: Literal["{trace_type}"]')
    header = f"class {dict_name(node)}(TypedDict, total=False):"
    return "\n".join([header, *(lines or ["    pass"])])


def build_trace_dict(trace_nodes: Sequence[SchemaNode]) -> str:
    names = sorted(dict_name(node) for node in trace_nodes)
    return f'TraceDict: TypeAlias = "{" | ".join(names)}"'


FIGURE_DICT = """\
class FigureDict(TypedDict, total=False):
    data: Sequence[Trace | TraceDict] | None
    layout: _go.Layout | LayoutDict | None
    frames: Sequence[_go.Frame | FrameDict] | None"""
