#                   --- THIS FILE IS AUTO-GENERATED ---
# Modifications will be overwitten the next time code generation run.

from plotly.basedatatypes import BaseTraceHierarchyType as _BaseTraceHierarchyType
import copy as _copy
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from plotly.types import Histogram2dContourMarkerDict


class Marker(_BaseTraceHierarchyType["Histogram2dContourMarkerDict"]):
    _parent_path_str = "histogram2dcontour"
    _path_str = "histogram2dcontour.marker"
    _valid_props = {"color"}

    @property
    def color(self):
        """
        Sets the aggregation data.

        The 'color' property is an array that may be specified as a tuple,
        list, numpy array, or pandas Series

        Returns
        -------
        numpy.ndarray
        """
        return self["color"]

    @color.setter
    def color(self, val):
        self["color"] = val

    @property
    def _prop_descriptions(self):
        return """\
        color
            Sets the aggregation data.
        """

    def __init__(self, arg=None, color=None, **kwargs):
        """
        Construct a new Marker object

        Parameters
        ----------
        arg
            dict of properties compatible with this constructor or
            an instance of
            :class:`plotly.graph_objs.histogram2dcontour.Marker`
        color
            Sets the aggregation data.

        Returns
        -------
        Marker
        """
        super().__init__("marker")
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
The first argument to the plotly.graph_objs.histogram2dcontour.Marker
constructor must be a dict or
an instance of :class:`plotly.graph_objs.histogram2dcontour.Marker`""")

        self._skip_invalid = kwargs.pop("skip_invalid", False)
        self._validate = kwargs.pop("_validate", True)

        self._set_property("color", arg, color)
        self._process_kwargs(**dict(arg, **kwargs))
        self._skip_invalid = False
