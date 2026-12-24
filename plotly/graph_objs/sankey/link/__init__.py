from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ._colorscale import Colorscale
    from ._hoverlabel import Hoverlabel
    from ._line import Line
    from ._textfont import Textfont
    from . import hoverlabel

    __all__ = ["hoverlabel", "Colorscale", "Hoverlabel", "Line", "Textfont"]
else:
    from _plotly_utils.importers import relative_import

    __all__, __getattr__, __dir__ = relative_import(
        __name__,
        [".hoverlabel"],
        [
            "._colorscale.Colorscale",
            "._hoverlabel.Hoverlabel",
            "._line.Line",
            "._textfont.Textfont",
        ],
    )
