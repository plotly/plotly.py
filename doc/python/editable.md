---
jupyter:
  jupytext:
    notebook_metadata_filter: all
    text_representation:
      extension: .md
      format_name: markdown
      format_version: '1.3'
      jupytext_version: 1.16.4
  kernelspec:
    display_name: Python 3 (ipykernel)
    language: python
    name: python3
  language_info:
    codemirror_mode:
      name: ipython
      version: 3
    file_extension: .py
    mimetype: text/x-python
    name: python
    nbconvert_exporter: python
    pygments_lexer: ipython3
    version: 3.9.19
  plotly:
    description: Which graph properties you can edit interactively when editable
      is True in the figure config.
    display_as: file_settings
    language: python
    layout: base
    name: Editable Charts
    order: 11.5
    page_type: u-guide
    permalink: python/editable/
    thumbnail: thumbnail/modebar-icons.png
---

## Editable Charts

Set `editable` to `True` in the figure `config` to let viewers change some layout
properties directly on the chart (click text to edit it, drag to move or resize
items, and so on). This page lists those properties and shows them on one
example figure.

For other configuration keys, see [Configuration Options](/python/configuration-options/).

### Enable Editable Mode

Pass `config=dict(editable=True)` to `fig.show()`. In Dash, pass the same
dictionary to the `config` prop of `dcc.Graph`.

```python
import plotly.graph_objects as go

fig = go.Figure()
fig.add_trace(
    go.Scatter(
        x=[1, 2, 3, 4],
        y=[10, 15, 13, 17],
        mode="markers+lines",
        name="Series A",
        marker=dict(
            size=12,
            color=[1, 2, 3, 4],
            colorscale="Viridis",
            showscale=True,
            colorbar=dict(title="Intensity"),
        ),
    )
)
fig.add_trace(
    go.Scatter(
        x=[1, 2, 3, 4],
        y=[16, 5, 11, 9],
        mode="lines",
        name="Series B",
    )
)
fig.add_shape(
    type="rect",
    x0=1.5,
    x1=2.5,
    y0=8,
    y1=14,
    line=dict(color="RoyalBlue"),
    fillcolor="LightSkyBlue",
    opacity=0.4,
)
fig.add_annotation(
    x=3.2,
    y=17,
    text="Click annotation text<br>or drag to move",
    showarrow=True,
    arrowhead=1,
)
fig.update_layout(
    title="Click titles, legend, colorbar, or shape to edit",
    xaxis_title="X Axis Title",
    yaxis_title="Y Axis Title",
    legend_title_text="Legend",
)

config = {
    "editable": True,
    # Optional: add / erase shapes from the modebar
    "modeBarButtonsToAdd": [
        "drawline",
        "drawopenpath",
        "drawclosedpath",
        "drawcircle",
        "drawrect",
        "eraseshape",
    ],
}

fig.show(config=config)
```

Try the interactions below on the figure above:

- Click the **chart title**, **axis titles**, **legend entry names**, **annotation
  text**, or **colorbar title** to edit the text
- Click axis-range endpoints to edit the **axis min / max**
- Drag the **legend** or **colorbar** to move them
- Drag the **annotation** text or arrowhead to reposition it
- Drag the **shape** edges to resize it, or its interior to move it
- Use the shape-drawing / erase buttons on the modebar to **add or remove shapes**

### Editable Properties

When `config["editable"]` is `True`, these graph properties can be edited in the
UI:

| Property | How to edit |
| --- | --- |
| Chart title | Click the title text |
| Axis titles | Click an axis title |
| Axis ranges (min and max) | Click the range endpoints |
| Shape position | Drag edges to resize; drag the center to move |
| Shape addition and removal | Use the shape-drawing and erase modebar buttons (add them with `modeBarButtonsToAdd` as above) |
| Annotation text | Click the annotation text |
| Annotation position | Drag the text or arrowhead |
| Legend trace names | Click a legend item name |
| Legend position | Drag the legend |
| Colorbar title | Click the colorbar title |
| Colorbar position | Drag the colorbar |

#### Shape polygon vertices

Dragging individual **polygon vertices** is a special case. Those handles are
available only when:

- the **individual shape** has `editable=True`, and
- chart-wide `config["editable"]` is `False`

See [Shapes](/python/shapes/) for examples that set `editable=True` on a shape
itself.

### Related

- [Configuration Options](/python/configuration-options/) — other `config` keys such as `scrollZoom` and modebar controls
- [Shapes](/python/shapes/) — drawing shapes and per-shape `editable`
- [Text and Annotations](/python/text-and-annotations/) — annotation layout
- [Legend](/python/legend/) — legend positioning and styling
