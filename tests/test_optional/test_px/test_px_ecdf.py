import json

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


@pytest.mark.parametrize("kwargs,shape", [(dict(x="a"), "hv"), (dict(y="a"), "vh")])
def test_ecdf_line_shape_follows_inferred_orientation(constructor, kwargs, shape):
    fig = px.ecdf(constructor(DATA), **kwargs)
    assert fig.data[0].line.shape == shape


@pytest.mark.parametrize("base", ["x", "y"])
@pytest.mark.parametrize("marginal", ["rug", "box", "violin", "histogram"])
def test_ecdf_marginal_shows_original_data(constructor, base, marginal):
    fig = px.ecdf(constructor(DATA), **{base: "a"}, marginal=marginal)
    assert_allclose(np.asarray(fig.data[0][base], dtype=float), [1, 1, 2, 2, 3])
    assert sorted(fig.data[1][base]) == [1, 2, 2, 3]


@pytest.mark.parametrize("orientation", ["v", "h"])
def test_ecdf_reversed_is_deprecated_alias(constructor, orientation):
    base = "x" if orientation == "v" else "y"
    df = constructor(DATA)
    with pytest.warns(DeprecationWarning, match="'reversed'") as record:
        fig = px.ecdf(df, **{base: "a"}, ecdfmode="reversed")
    # the warning must point at the caller, or Python hides it by default
    assert record[0].filename == __file__
    assert fig == px.ecdf(df, **{base: "a"}, ecdfmode="complementary")


def test_ecdf_invalid_mode():
    with pytest.raises(ValueError, match="`ecdfmode` must be one of"):
        px.ecdf(x=[1, 2, 3], ecdfmode="bogus")


# "a" and "b" are also the plotted columns, which must keep their values
@pytest.mark.parametrize("text", ["name", "a", "b"])
def test_ecdf_leading_point_has_no_text(constructor, text):
    data = dict(DATA, name=["r1", "r2", "r3", "r4"])
    fig = px.ecdf(constructor(data), x="a", y="b", text=text, ecdfnorm=None)
    trace = fig.data[0]
    # rows sorted by "a", after the leading point
    expected = [""] + [data[text][i] for i in [1, 2, 3, 0]]
    if text == "b":
        expected[1:] = [2, 5, 9, 10]  # "b" holds the cumulative sum
    assert json.loads(fig.to_json())["data"][0]["text"] == expected
    assert_allclose(np.asarray(trace.x, dtype=float), [1, 1, 2, 2, 3])
    assert_allclose(np.asarray(trace.y, dtype=float), [0, 2, 5, 9, 10])


def test_ecdf_missing_text_stays_missing(constructor):
    data = {"a": [1, 2, 3], "label": [1.5, None, 2.5]}
    fig = px.ecdf(constructor(data), x="a", text="label")
    assert json.loads(fig.to_json())["data"][0]["text"] == ["", 1.5, None, 2.5]


def test_ecdf_empty_data_with_text(constructor):
    fig = px.ecdf(constructor({"a": [], "label": []}), x="a", text="label")
    assert len(fig.data) == 1
    assert len(fig.data[0].text) == 0
