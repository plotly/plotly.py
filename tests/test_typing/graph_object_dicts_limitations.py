"""
A little compendium of code that is problematic but not caught by the type checkers (for
performance/memory/schema-limitation/complexity reasons).

As types are added or improved, lines here can be removed.
"""

from plotly.types import LayoutDict, ScatterDict, ScatterMarkerDict

# The schema lists 486 symbols, so a symbol is typed as any string or number, as in plotly.js.
unchecked_marker_symbol: ScatterMarkerDict = {"symbol": "not-a-symbol"}

# A color is typed as any string, because Python types cannot describe a string format.
unchecked_color: ScatterMarkerDict = {"color": "not-a-color"}

# The schema limits opacity to between 0 and 1, and Python types cannot describe a range of numbers.
unchecked_number_range: ScatterMarkerDict = {"opacity": 5}

# The schema sets a minimum width of 10, and Python types cannot describe a range of numbers.
unchecked_minimum: LayoutDict = {"width": -3.14}

# Flags combine with `+` in any order, which is too many spellings to list, so any string is accepted, as in plotly.js.
unchecked_flag_combination: ScatterDict = {"mode": "lines+sparkles"}

# An axis reference follows a pattern ("x", "x2", "x3", ...), and Python types cannot describe a string pattern.
unchecked_axis_reference: ScatterDict = {"xaxis": "banana"}

# The schema lists six dash names and mentions custom patterns only in its description, so only the six names are typed, as in plotly.js.
flagged_custom_dash_pattern: ScatterDict = {"line": {"dash": "5px,10px"}}  # type: ignore[typeddict-item]  # ty: ignore[invalid-argument-type]

# The schema mentions this encoded form of an array only in a description, and plotly.js does not type it either.
flagged_encoded_array: ScatterDict = {"y": {"dtype": "f8", "bdata": "AAAAAAAA8D8="}}  # type: ignore[typeddict-item]  # ty: ignore[invalid-argument-type]
