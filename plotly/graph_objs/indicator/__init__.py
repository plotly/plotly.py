import sys
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ._delta import Delta
    from ._domain import Domain
    from ._gauge import Gauge
    from ._legendgrouptitle import Legendgrouptitle
    from ._number import Number
    from ._title import Title
    from . import delta
    from . import gauge
    from . import legendgrouptitle
    from . import number
    from . import title

    __all__ = [
        "delta",
        "gauge",
        "legendgrouptitle",
        "number",
        "title",
        "Delta",
        "Domain",
        "Gauge",
        "Legendgrouptitle",
        "Number",
        "Title",
    ]
else:
    from _plotly_utils.importers import relative_import

    __all__, __getattr__, __dir__ = relative_import(
        __name__,
        [".delta", ".gauge", ".legendgrouptitle", ".number", ".title"],
        [
            "._delta.Delta",
            "._domain.Domain",
            "._gauge.Gauge",
            "._legendgrouptitle.Legendgrouptitle",
            "._number.Number",
            "._title.Title",
        ],
    )
