"""
A little compendium of things that are known to not be typed (performance/memory/complexity reasons).

As types are added or improved, lines here start to fail the type check and should be removed.
"""

from plotly.types import LayoutDict, ScatterDict, ScatterMarkerDict

unchecked_marker_symbol: ScatterMarkerDict = {"symbol": "hexagram-shaped"}
unchecked_color: ScatterMarkerDict = {"color": "not-a-color"}
unchecked_number_range: ScatterMarkerDict = {"opacity": 5}
unchecked_minimum: LayoutDict = {"width": 1}
unchecked_flag_combination: ScatterDict = {"mode": "lines+sparkles"}
unchecked_axis_reference: ScatterDict = {"xaxis": "banana"}
unchecked_line_style: ScatterDict = {"line": {"dash": "wavy"}}
