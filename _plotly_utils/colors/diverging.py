"""
Diverging color scales are appropriate for continuous data that has a natural midpoint \
other otherwise informative special value, such as 0 altitude, or the boiling point
of a liquid. The color scales in this module are \
mostly meant to be passed in as the `color_continuous_scale` argument to various \
functions, and to be used with the `color_continuous_midpoint` argument.
"""

# `x as x` tells type checkers that the import is a public re-export
from .colorbrewer import (  # noqa: F401
    BrBG as BrBG,
    PRGn as PRGn,
    PiYG as PiYG,
    PuOr as PuOr,
    RdBu as RdBu,
    RdGy as RdGy,
    RdYlBu as RdYlBu,
    RdYlGn as RdYlGn,
    Spectral as Spectral,
    BrBG_r as BrBG_r,
    PRGn_r as PRGn_r,
    PiYG_r as PiYG_r,
    PuOr_r as PuOr_r,
    RdBu_r as RdBu_r,
    RdGy_r as RdGy_r,
    RdYlBu_r as RdYlBu_r,
    RdYlGn_r as RdYlGn_r,
    Spectral_r as Spectral_r,
)
from .cmocean import (  # noqa: F401
    balance as balance,
    delta as delta,
    curl as curl,
    oxy as oxy,
    balance_r as balance_r,
    delta_r as delta_r,
    curl_r as curl_r,
    oxy_r as oxy_r,
)
from .carto import (  # noqa: F401
    Armyrose as Armyrose,
    Fall as Fall,
    Geyser as Geyser,
    Temps as Temps,
    Tealrose as Tealrose,
    Tropic as Tropic,
    Earth as Earth,
    Armyrose_r as Armyrose_r,
    Fall_r as Fall_r,
    Geyser_r as Geyser_r,
    Temps_r as Temps_r,
    Tealrose_r as Tealrose_r,
    Tropic_r as Tropic_r,
    Earth_r as Earth_r,
)

from .plotlyjs import (  # noqa: F401
    Picnic as Picnic,
    Portland as Portland,
    Picnic_r as Picnic_r,
    Portland_r as Portland_r,
)

from ._swatches import _swatches, _swatches_continuous


def swatches(template=None):
    return _swatches(__name__, globals(), template)


swatches.__doc__ = _swatches.__doc__


def swatches_continuous(template=None):
    return _swatches_continuous(__name__, globals(), template)


swatches_continuous.__doc__ = _swatches_continuous.__doc__


__all__ = ["swatches"]
