import numpy as np
from numpy.testing import assert_allclose
import plotly.express as px
import pytest

# unsorted values (with a tie) to check sorting and cumulation
DATA = {"a": [3, 1, 2, 2], "b": [1, 2, 3, 4]}


@pytest.mark.parametrize("orientation", ["v", "h"])
@pytest.mark.parametrize("ecdfmode", ["standard", "complementary"])
def test_ecdf_starts_at_zero_and_is_harmonized(constructor, orientation, ecdfmode):
    base, var = ("x", "y") if orientation == "v" else ("y", "x")
    fig = px.ecdf(
        constructor(DATA),
        **{base: "a"},
        orientation=orientation,
        ecdfmode=ecdfmode,
    )
    trace = fig.data[0]
    assert trace.orientation == orientation
    # "h" is the mirror image of "v": steps are drawn along the other axis
    assert trace.line.shape == ("hv" if orientation == "v" else "vh")

    # one extra leading point, so that the ECDF starts from zero (or the total)
    assert_allclose(np.asarray(trace[base], dtype=float), [1, 1, 2, 2, 3])
    expected = [0, 0.25, 0.5, 0.75, 1.0]
    if ecdfmode == "complementary":
        expected = expected[::-1]
    assert_allclose(np.asarray(trace[var], dtype=float), expected)


def test_ecdf_weighted_and_unnormalized(constructor):
    fig = px.ecdf(constructor(DATA), x="a", y="b", orientation="v", ecdfnorm=None)
    trace = fig.data[0]
    assert_allclose(np.asarray(trace.x, dtype=float), [1, 1, 2, 2, 3])
    assert_allclose(np.asarray(trace.y, dtype=float), [0, 2, 5, 9, 10])
