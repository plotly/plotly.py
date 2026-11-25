from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ._vocabulary import Calendar
    from ._vocabulary import Dash
    from ._vocabulary import AxisType
    from ._vocabulary import XRef
    from ._vocabulary import YRef
    from ._vocabulary import PatternShape
    from ._vocabulary import TransitionEasing
    from ._vocabulary import TraceType
    from ._vocabulary import Trace

    __all__ = [
        "Calendar",
        "Dash",
        "AxisType",
        "XRef",
        "YRef",
        "PatternShape",
        "TransitionEasing",
        "TraceType",
        "Trace",
    ]
else:
    from _plotly_utils.importers import relative_import

    __all__, __getattr__, __dir__ = relative_import(
        __name__,
        [],
        [
            "._vocabulary.Calendar",
            "._vocabulary.Dash",
            "._vocabulary.AxisType",
            "._vocabulary.XRef",
            "._vocabulary.YRef",
            "._vocabulary.PatternShape",
            "._vocabulary.TransitionEasing",
            "._vocabulary.TraceType",
            "._vocabulary.Trace",
        ],
    )
