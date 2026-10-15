import sys
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ._angularaxis import AngularAxis
    from ._domain import Domain
    from ._radialaxis import RadialAxis
    from . import angularaxis
    from . import radialaxis

    __all__ = ["angularaxis", "radialaxis", "AngularAxis", "Domain", "RadialAxis"]
else:
    from _plotly_utils.importers import relative_import

    __all__, __getattr__, __dir__ = relative_import(
        __name__,
        [".angularaxis", ".radialaxis"],
        ["._angularaxis.AngularAxis", "._domain.Domain", "._radialaxis.RadialAxis"],
    )
