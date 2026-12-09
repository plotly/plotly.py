import plotly.express as px
import inspect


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


def test_empty_color_discrete_sequence_falls_back_to_default():
    # An empty sequence behaves like an unset one (as it already does for
    # symbol_sequence/line_dash_sequence) instead of raising
    # ZeroDivisionError from a modulo by the sequence length.
    fig_empty = px.scatter(
        x=[1, 2], y=[2, 3], color=["a", "b"], color_discrete_sequence=[]
    )
    fig_default = px.scatter(x=[1, 2], y=[2, 3], color=["a", "b"])
    assert [trace.marker.color for trace in fig_empty.data] == [
        trace.marker.color for trace in fig_default.data
    ]
    # Same for chart types that build their color mapping separately (pie)
    fig_pie = px.pie(values=[1, 2], names=["a", "b"], color_discrete_sequence=[])
    assert fig_pie.data[0].marker.colors == (
        px.pie(values=[1, 2], names=["a", "b"]).data[0].marker.colors
    )
