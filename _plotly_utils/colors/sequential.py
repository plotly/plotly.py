"""
Sequential color scales are appropriate for most continuous data, but in some cases it \
can be helpful to use a `plotly.colors.diverging` or \
`plotly.colors.cyclical` scale instead. The color scales in this module are \
mostly meant to be passed in as the `color_continuous_scale` argument to various functions.
"""

from __future__ import annotations as _annotations
from typing import TYPE_CHECKING as _TYPE_CHECKING

from ._swatches import _swatches, _swatches_continuous

if _TYPE_CHECKING:
    from plotly.types import Color


def swatches(template=None):
    return _swatches(__name__, globals(), template)


swatches.__doc__ = _swatches.__doc__


def swatches_continuous(template=None):
    return _swatches_continuous(__name__, globals(), template)


swatches_continuous.__doc__ = _swatches_continuous.__doc__

Plotly3: list[Color] = [
    "#0508b8",
    "#1910d8",
    "#3c19f0",
    "#6b1cfb",
    "#981cfd",
    "#bf1cfd",
    "#dd2bfd",
    "#f246fe",
    "#fc67fd",
    "#fe88fc",
    "#fea5fd",
    "#febefe",
    "#fec3fe",
]

Viridis: list[Color] = [
    "#440154",
    "#482878",
    "#3e4989",
    "#31688e",
    "#26828e",
    "#1f9e89",
    "#35b779",
    "#6ece58",
    "#b5de2b",
    "#fde725",
]
Cividis: list[Color] = [
    "#00224e",
    "#123570",
    "#3b496c",
    "#575d6d",
    "#707173",
    "#8a8678",
    "#a59c74",
    "#c3b369",
    "#e1cc55",
    "#fee838",
]

Inferno: list[Color] = [
    "#000004",
    "#1b0c41",
    "#4a0c6b",
    "#781c6d",
    "#a52c60",
    "#cf4446",
    "#ed6925",
    "#fb9b06",
    "#f7d13d",
    "#fcffa4",
]
Magma: list[Color] = [
    "#000004",
    "#180f3d",
    "#440f76",
    "#721f81",
    "#9e2f7f",
    "#cd4071",
    "#f1605d",
    "#fd9668",
    "#feca8d",
    "#fcfdbf",
]
Plasma: list[Color] = [
    "#0d0887",
    "#46039f",
    "#7201a8",
    "#9c179e",
    "#bd3786",
    "#d8576b",
    "#ed7953",
    "#fb9f3a",
    "#fdca26",
    "#f0f921",
]
Turbo: list[Color] = [
    "#30123b",
    "#4145ab",
    "#4675ed",
    "#39a2fc",
    "#1bcfd4",
    "#24eca6",
    "#61fc6c",
    "#a4fc3b",
    "#d1e834",
    "#f3c63a",
    "#fe9b2d",
    "#f36315",
    "#d93806",
    "#b11901",
    "#7a0402",
]

Cividis_r = Cividis[::-1]
Inferno_r = Inferno[::-1]
Magma_r = Magma[::-1]
Plasma_r = Plasma[::-1]
Plotly3_r = Plotly3[::-1]
Turbo_r = Turbo[::-1]
Viridis_r = Viridis[::-1]

from .plotlyjs import (  # noqa: E402 F401
    Blackbody as Blackbody,
    Bluered as Bluered,
    Electric as Electric,
    Hot as Hot,
    Jet as Jet,
    Rainbow as Rainbow,
    Blackbody_r as Blackbody_r,
    Bluered_r as Bluered_r,
    Electric_r as Electric_r,
    Hot_r as Hot_r,
    Jet_r as Jet_r,
    Rainbow_r as Rainbow_r,
)

from .colorbrewer import (  # noqa: E402 F401
    Blues as Blues,
    BuGn as BuGn,
    BuPu as BuPu,
    GnBu as GnBu,
    Greens as Greens,
    Greys as Greys,
    OrRd as OrRd,
    Oranges as Oranges,
    PuBu as PuBu,
    PuBuGn as PuBuGn,
    PuRd as PuRd,
    Purples as Purples,
    RdBu as RdBu,
    RdPu as RdPu,
    Reds as Reds,
    YlGn as YlGn,
    YlGnBu as YlGnBu,
    YlOrBr as YlOrBr,
    YlOrRd as YlOrRd,
    Blues_r as Blues_r,
    BuGn_r as BuGn_r,
    BuPu_r as BuPu_r,
    GnBu_r as GnBu_r,
    Greens_r as Greens_r,
    Greys_r as Greys_r,
    OrRd_r as OrRd_r,
    Oranges_r as Oranges_r,
    PuBu_r as PuBu_r,
    PuBuGn_r as PuBuGn_r,
    PuRd_r as PuRd_r,
    Purples_r as Purples_r,
    RdBu_r as RdBu_r,
    RdPu_r as RdPu_r,
    Reds_r as Reds_r,
    YlGn_r as YlGn_r,
    YlGnBu_r as YlGnBu_r,
    YlOrBr_r as YlOrBr_r,
    YlOrRd_r as YlOrRd_r,
)

from .cmocean import (  # noqa: E402 F401
    turbid as turbid,
    thermal as thermal,
    haline as haline,
    solar as solar,
    ice as ice,
    gray as gray,
    deep as deep,
    dense as dense,
    algae as algae,
    matter as matter,
    speed as speed,
    amp as amp,
    tempo as tempo,
    turbid_r as turbid_r,
    thermal_r as thermal_r,
    haline_r as haline_r,
    solar_r as solar_r,
    ice_r as ice_r,
    gray_r as gray_r,
    deep_r as deep_r,
    dense_r as dense_r,
    algae_r as algae_r,
    matter_r as matter_r,
    speed_r as speed_r,
    amp_r as amp_r,
    tempo_r as tempo_r,
)

from .carto import (  # noqa: E402 F401
    Burg as Burg,
    Burgyl as Burgyl,
    Redor as Redor,
    Oryel as Oryel,
    Peach as Peach,
    Pinkyl as Pinkyl,
    Mint as Mint,
    Blugrn as Blugrn,
    Darkmint as Darkmint,
    Emrld as Emrld,
    Aggrnyl as Aggrnyl,
    Bluyl as Bluyl,
    Teal as Teal,
    Tealgrn as Tealgrn,
    Purp as Purp,
    Purpor as Purpor,
    Sunset as Sunset,
    Magenta as Magenta,
    Sunsetdark as Sunsetdark,
    Agsunset as Agsunset,
    Brwnyl as Brwnyl,
    Burg_r as Burg_r,
    Burgyl_r as Burgyl_r,
    Redor_r as Redor_r,
    Oryel_r as Oryel_r,
    Peach_r as Peach_r,
    Pinkyl_r as Pinkyl_r,
    Mint_r as Mint_r,
    Blugrn_r as Blugrn_r,
    Darkmint_r as Darkmint_r,
    Emrld_r as Emrld_r,
    Aggrnyl_r as Aggrnyl_r,
    Bluyl_r as Bluyl_r,
    Teal_r as Teal_r,
    Tealgrn_r as Tealgrn_r,
    Purp_r as Purp_r,
    Purpor_r as Purpor_r,
    Sunset_r as Sunset_r,
    Magenta_r as Magenta_r,
    Sunsetdark_r as Sunsetdark_r,
    Agsunset_r as Agsunset_r,
    Brwnyl_r as Brwnyl_r,
)

__all__ = ["swatches"]
