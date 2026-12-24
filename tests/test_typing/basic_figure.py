"""Plotly's main entry points can be imported and used without type errors."""

import plotly.colors
import plotly.express as px
import plotly.graph_objects as go
import plotly.io as pio
from plotly.subplots import make_subplots
from plotly.types import Color

fig = go.Figure()
fig.add_scatter(y=[1, 2])
fig.update_layout(title="x")
scatter = go.Scatter(x=[1], y=[2])
widget = go.FigureWidget()
grid = make_subplots(rows=1, cols=2)
viridis = px.colors.sequential.Viridis
twilight = plotly.colors.cyclical.Twilight
html = pio.to_html(fig)
red: Color = "red"
