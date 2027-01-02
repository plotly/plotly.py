"""Only types can be imported from plotly.types, not the helpers used to define them."""

from plotly.types import AxisType, Color, ScatterDict

axis_type: AxisType = "log"
color: Color = "red"
trace: ScatterDict = {"mode": "lines"}

from plotly.types import Literal  # type: ignore[attr-defined]  # ty: ignore[missing-module-member]
from plotly.types import TypedDict  # type: ignore[attr-defined]  # ty: ignore[missing-module-member]
from plotly.types import TYPE_CHECKING  # type: ignore[attr-defined]  # ty: ignore[missing-module-member]
