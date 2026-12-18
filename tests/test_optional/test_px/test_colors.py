import plotly.express as px
import inspect

import pytest


def test_reversed_colorscale():
    fig1 = px.scatter(
        x=[1, 2], y=[2, 3], color=[3, 4], color_continuous_scale="plasma_r"
    )
    fig2 = px.scatter(x=[1, 2], y=[2, 3], color=[3, 4], color_continuous_scale="plasma")
    colors1 = [val[1] for val in fig1.layout.coloraxis.colorscale]
    colors2 = [val[1] for val in fig2.layout.coloraxis.colorscale]
    assert colors1 == colors2[::-1]
    fig1 = px.scatter(
        x=[1, 2],
        y=[2, 3],
        color=[3, 4],
        color_continuous_scale=px.colors.sequential.Plasma,
    )
    fig2 = px.scatter(
        x=[1, 2],
        y=[2, 3],
        color=[3, 4],
        color_continuous_scale=px.colors.sequential.Plasma_r,
    )
    colors1 = [val[1] for val in fig1.layout.coloraxis.colorscale]
    colors2 = [val[1] for val in fig2.layout.coloraxis.colorscale]
    assert colors1 == colors2[::-1]


def test_r_colorscales():
    for colorscale_members in [
        inspect.getmembers(px.colors.sequential),
        inspect.getmembers(px.colors.diverging),
        inspect.getmembers(px.colors.cyclical),
        inspect.getmembers(px.colors.qualitative),
        inspect.getmembers(px.colors.carto),
        inspect.getmembers(px.colors.cmocean),
        inspect.getmembers(px.colors.colorbrewer),
        inspect.getmembers(px.colors.plotlyjs),
    ]:
        scale_names = [
            c[0]
            for c in colorscale_members
            if isinstance(c, tuple)
            and len(c) == 2
            and isinstance(c[0], str)
            and isinstance(c[1], list)
            and not c[0].startswith("_")
        ]
        for scale in scale_names:
            if scale.endswith("_r"):
                assert scale.replace("_r", "") in scale_names
            else:
                assert scale + "_r" in scale_names


def test_color_categorical_dtype():
    df = px.data.tips()
    df["day"] = df["day"].astype("category")
    px.scatter(
        df[df.day != df.day.cat.categories[0]], x="total_bill", y="tip", color="day"
    )


def test_color_continuous_scale_autocolorscale():
    # User-provided colorscale should override template autocolorscale=True
    fig = px.scatter(
        x=[1, 2],
        y=[1, 2],
        color=[1, 2],
        color_continuous_scale="Viridis",
        template=dict(layout_coloraxis_autocolorscale=True),
    )
    assert fig.layout.coloraxis1.autocolorscale is False

    # Without user-provided colorscale, template autocolorscale should be respected
    fig2 = px.scatter(
        x=[1, 2],
        y=[1, 2],
        color=[1, 2],
        template=dict(layout_coloraxis_autocolorscale=True),
    )
    assert fig2.layout.coloraxis1.autocolorscale is None


@pytest.mark.parametrize("function", ["scatter", "imshow", "density_heatmap"])
@pytest.mark.parametrize("with_sequential", [False, True])
def test_template_coloraxis_colorscale(function, with_sequential):
    axis_scale = ((0.0, "red"), (0.08, "green"), (1.0, "blue"))
    template = dict(layout_coloraxis_colorscale=axis_scale)
    if with_sequential:
        template["layout_colorscale_sequential"] = ["black", "white"]

    if function == "scatter":
        fig = px.scatter(x=[1, 2], y=[2, 3], color=[3, 4], template=template)
    elif function == "imshow":
        fig = px.imshow([[1, 20], [20, 1]], template=template)
    else:
        fig = px.density_heatmap(
            x=[1, 2], y=[2, 3], marginal_x="histogram", template=template
        )
        assert fig.data[1].marker.color == "red"

    assert fig.layout.coloraxis.colorscale == axis_scale


def test_color_continuous_scale_precedes_template_coloraxis(monkeypatch):
    template = dict(layout_coloraxis_colorscale=["red", "blue"])
    kwargs = dict(x=[1, 2], y=[2, 3], marginal_x="histogram", template=template)
    monkeypatch.setattr(px.defaults, "color_continuous_scale", ["pink", "white"])

    fig = px.density_heatmap(**kwargs)
    assert fig.layout.coloraxis.colorscale == ((0.0, "pink"), (1.0, "white"))
    assert fig.data[1].marker.color == "pink"

    fig = px.density_heatmap(**kwargs, color_continuous_scale="Viridis")
    assert fig.layout.coloraxis.colorscale[0][1] == "#440154"
    assert fig.data[1].marker.color == "#440154"
