#                   --- THIS FILE IS AUTO-GENERATED ---
# Modifications will be overwitten the next time code generation run.

from plotly.basedatatypes import BaseTraceHierarchyType as _BaseTraceHierarchyType
import copy as _copy
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from plotly.types import ParcoordsUnselectedLineDict


class Line(_BaseTraceHierarchyType["ParcoordsUnselectedLineDict"]):
    _parent_path_str = "parcoords.unselected"
    _path_str = "parcoords.unselected.line"
    _valid_props = {"color", "opacity"}

    @property
    def color(self):
        """
        Sets the base color of unselected lines. in connection with
        `unselected.line.opacity`.

        The 'color' property is a color and may be specified as a string in the following formats:
          - hex or short hex (e.g. '#d3d3d3', '#d3d')
          - hex or short hex with alpha (e.g. '#d3d3d380', '#d3d8')
          - rgb (e.g. 'rgb(255, 0, 0)', 'rgb(255 0 0)')
          - rgba (e.g. 'rgba(255, 0, 0, 0.5)', 'rgba(255 0 0 / 0.5)')
          - hsl (e.g. 'hsl(0, 100%, 50%)', 'hsl(0deg 100% 50%)')
          - hsla (e.g. 'hsla(0, 100%, 50%, 0.5)', 'hsla(0deg 100% 50% / 0.5)')
          - hwb (e.g. 'hwb(0 0% 100%)')
          - lab/lch/oklab/oklch (e.g. 'oklch(0.7 0.15 180)')
          - color (e.g. 'color(display-p3 1 0 0)')
          - named colors (full list: https://www.w3.org/TR/css-color-4/#named-color)
          - Any other supported CSS 4 color format: https://www.w3.org/TR/css-color-4/

        Returns
        -------
        str
        """
        return self["color"]

    @color.setter
    def color(self, val):
        self["color"] = val

    @property
    def opacity(self):
        """
        Sets the opacity of unselected lines. The default "auto"
        decreases the opacity smoothly as the number of lines
        increases. Use 1 to achieve exact `unselected.line.color`.

        The 'opacity' property is a number and may be specified as:
          - An int or float in the interval [0, 1]

        Returns
        -------
        int|float
        """
        return self["opacity"]

    @opacity.setter
    def opacity(self, val):
        self["opacity"] = val

    @property
    def _prop_descriptions(self):
        return """\
        color
            Sets the base color of unselected lines. in connection
            with `unselected.line.opacity`.
        opacity
            Sets the opacity of unselected lines. The default
            "auto" decreases the opacity smoothly as the number of
            lines increases. Use 1 to achieve exact
            `unselected.line.color`.
        """

    def __init__(self, arg=None, color=None, opacity=None, **kwargs):
        """
        Construct a new Line object

        Parameters
        ----------
        arg
            dict of properties compatible with this constructor or
            an instance of
            :class:`plotly.graph_objs.parcoords.unselected.Line`
        color
            Sets the base color of unselected lines. in connection
            with `unselected.line.opacity`.
        opacity
            Sets the opacity of unselected lines. The default
            "auto" decreases the opacity smoothly as the number of
            lines increases. Use 1 to achieve exact
            `unselected.line.color`.

        Returns
        -------
        Line
        """
        super().__init__("line")
        if "_parent" in kwargs:
            self._parent = kwargs["_parent"]
            return

        if arg is None:
            arg = {}
        elif isinstance(arg, self.__class__):
            arg = arg.to_plotly_json()
        elif isinstance(arg, dict):
            arg = _copy.copy(arg)
        else:
            raise ValueError("""\
The first argument to the plotly.graph_objs.parcoords.unselected.Line
constructor must be a dict or
an instance of :class:`plotly.graph_objs.parcoords.unselected.Line`""")

        self._skip_invalid = kwargs.pop("skip_invalid", False)
        self._validate = kwargs.pop("_validate", True)

        self._set_property("color", arg, color)
        self._set_property("opacity", arg, opacity)
        self._process_kwargs(**dict(arg, **kwargs))
        self._skip_invalid = False
