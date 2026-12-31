#                   --- THIS FILE IS AUTO-GENERATED ---
# Modifications will be overwitten the next time code generation run.

from plotly.basedatatypes import BaseLayoutHierarchyType as _BaseLayoutHierarchyType
import copy as _copy


class Domainpad(_BaseLayoutHierarchyType):
    _parent_path_str = "layout.xaxis"
    _path_str = "layout.xaxis.domainpad"
    _valid_props = {"bottom", "left", "right", "top"}

    @property
    def bottom(self):
        """
        Sets the space in pixels to reserve inside the bottom edge of
        `domain`. Applies to y axes only.

        The 'bottom' property is a number and may be specified as:
          - An int or float in the interval [0, inf]

        Returns
        -------
        int|float
        """
        return self["bottom"]

    @bottom.setter
    def bottom(self, val):
        self["bottom"] = val

    @property
    def left(self):
        """
        Sets the space in pixels to reserve inside the left edge of
        `domain`. Applies to x axes only.

        The 'left' property is a number and may be specified as:
          - An int or float in the interval [0, inf]

        Returns
        -------
        int|float
        """
        return self["left"]

    @left.setter
    def left(self, val):
        self["left"] = val

    @property
    def right(self):
        """
        Sets the space in pixels to reserve inside the right edge of
        `domain`. Applies to x axes only.

        The 'right' property is a number and may be specified as:
          - An int or float in the interval [0, inf]

        Returns
        -------
        int|float
        """
        return self["right"]

    @right.setter
    def right(self, val):
        self["right"] = val

    @property
    def top(self):
        """
        Sets the space in pixels to reserve inside the top edge of
        `domain`. Applies to y axes only.

        The 'top' property is a number and may be specified as:
          - An int or float in the interval [0, inf]

        Returns
        -------
        int|float
        """
        return self["top"]

    @top.setter
    def top(self, val):
        self["top"] = val

    @property
    def _prop_descriptions(self):
        return """\
        bottom
            Sets the space in pixels to reserve inside the bottom
            edge of `domain`. Applies to y axes only.
        left
            Sets the space in pixels to reserve inside the left
            edge of `domain`. Applies to x axes only.
        right
            Sets the space in pixels to reserve inside the right
            edge of `domain`. Applies to x axes only.
        top
            Sets the space in pixels to reserve inside the top edge
            of `domain`. Applies to y axes only.
        """

    def __init__(
        self, arg=None, bottom=None, left=None, right=None, top=None, **kwargs
    ):
        """
        Construct a new Domainpad object

        Sets the space in pixels to reserve inside the edges of
        `domain`. Because `domain` is a fraction of the plot area, the
        gap between subplots changes with the figure size. `domainpad`
        keeps the same size in pixels at all figure sizes, so it can
        hold content with a fixed size, such as a subplot title. x axes
        use `left` and `right`. y axes use `top` and `bottom`. If the
        padding needs more room than the domain has, the two pads
        shrink by the same factor, and the plot area keeps a length of
        at least 2 pixels. An axis that sets `overlaying` ignores its
        own `domainpad` and uses the `domainpad` of the axis it
        overlays, so that both axes share the same plot area.

        Parameters
        ----------
        arg
            dict of properties compatible with this constructor or
            an instance of
            :class:`plotly.graph_objs.layout.xaxis.Domainpad`
        bottom
            Sets the space in pixels to reserve inside the bottom
            edge of `domain`. Applies to y axes only.
        left
            Sets the space in pixels to reserve inside the left
            edge of `domain`. Applies to x axes only.
        right
            Sets the space in pixels to reserve inside the right
            edge of `domain`. Applies to x axes only.
        top
            Sets the space in pixels to reserve inside the top edge
            of `domain`. Applies to y axes only.

        Returns
        -------
        Domainpad
        """
        super().__init__("domainpad")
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
The first argument to the plotly.graph_objs.layout.xaxis.Domainpad
constructor must be a dict or
an instance of :class:`plotly.graph_objs.layout.xaxis.Domainpad`""")

        self._skip_invalid = kwargs.pop("skip_invalid", False)
        self._validate = kwargs.pop("_validate", True)

        self._set_property("bottom", arg, bottom)
        self._set_property("left", arg, left)
        self._set_property("right", arg, right)
        self._set_property("top", arg, top)
        self._process_kwargs(**dict(arg, **kwargs))
        self._skip_invalid = False
