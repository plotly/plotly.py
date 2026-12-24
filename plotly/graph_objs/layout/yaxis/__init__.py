from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ._autorangeoptions import Autorangeoptions
    from ._domainpad import Domainpad
    from ._minor import Minor
    from ._rangebreak import Rangebreak
    from ._tickfont import Tickfont
    from ._tickformatstop import Tickformatstop
    from ._title import Title
    from ._unifiedhovertitle import Unifiedhovertitle
    from . import title

    __all__ = [
        "title",
        "Autorangeoptions",
        "Domainpad",
        "Minor",
        "Rangebreak",
        "Tickfont",
        "Tickformatstop",
        "Title",
        "Unifiedhovertitle",
    ]
else:
    from _plotly_utils.importers import relative_import

    __all__, __getattr__, __dir__ = relative_import(
        __name__,
        [".title"],
        [
            "._autorangeoptions.Autorangeoptions",
            "._domainpad.Domainpad",
            "._minor.Minor",
            "._rangebreak.Rangebreak",
            "._tickfont.Tickfont",
            "._tickformatstop.Tickformatstop",
            "._title.Title",
            "._unifiedhovertitle.Unifiedhovertitle",
        ],
    )
