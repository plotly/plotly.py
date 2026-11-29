import pytest

from plotly.colors import sample_colorscale
from plotly.exceptions import PlotlyError


@pytest.mark.parametrize("point", [-0.25, 1.25])
def test_sample_colorscale_rejects_out_of_range_points(point):
    colorscale = [[0.0, "rgb(0, 0, 0)"], [1.0, "rgb(255, 255, 255)"]]

    with pytest.raises(PlotlyError, match="must be between 0 and 1"):
        sample_colorscale(colorscale, [point])
