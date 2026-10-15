import sys
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ._marker import Marker
    from ._textfont import Textfont
    from . import marker

    __all__ = ["marker", "Marker", "Textfont"]
else:
    from _plotly_utils.importers import relative_import

    __all__, __getattr__, __dir__ = relative_import(
        __name__, [".marker"], ["._marker.Marker", "._textfont.Textfont"]
    )
