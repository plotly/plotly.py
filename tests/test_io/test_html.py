import pytest
import numpy as np
import re
import uuid
from html.parser import HTMLParser


import plotly.graph_objs as go
import plotly.io as pio
from plotly.io._utils import plotly_cdn_url
from plotly.offline import plot
from plotly.offline.offline import get_plotlyjs
from plotly.io._html import _generate_sri_hash

SCRIPT_BREAKOUT = "</script><img src=x onerror=alert(1)>"
ATTRIBUTE_BREAKOUT = 'x" onmouseover="alert(1)'
JS_STRING_BREAKOUT = "x');alert(1);('"


class _ElementCollector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.elements = []

    def handle_starttag(self, tag, attrs):
        self.elements.append((tag, dict(attrs)))


def _parse_elements(html):
    collector = _ElementCollector()
    collector.feed(html)
    return collector.elements


def _event_handlers(html):
    return [
        (tag, name)
        for tag, attrs in _parse_elements(html)
        for name in attrs
        if name.startswith("on")
    ]


def _script_bodies(html):
    return re.findall(r"<script>(.*?)</script>", html, flags=re.DOTALL)


@pytest.fixture
def fig1(request):
    return go.Figure(
        data=[
            {
                "type": "scatter",
                "y": np.array([2, 1, 3, 2, 4, 2]),
                "marker": {"color": "green"},
            }
        ],
        layout={"title": {"text": "Figure title"}},
    )


def test_versioned_cdn_included(fig1):
    assert plotly_cdn_url() in pio.to_html(fig1, include_plotlyjs="cdn")


def test_html_deterministic(fig1):
    div_id = "plotly-root"
    assert pio.to_html(fig1, include_plotlyjs="cdn", div_id=div_id) == pio.to_html(
        fig1, include_plotlyjs="cdn", div_id=div_id
    )


def test_cdn_includes_integrity_attribute(fig1):
    """Test that the CDN script tag includes an integrity attribute with SHA256 hash"""
    html_output = pio.to_html(fig1, include_plotlyjs="cdn")

    # Check that the script tag includes integrity attribute
    assert 'integrity="sha256-' in html_output
    assert 'crossorigin="anonymous"' in html_output

    # Verify it's in the correct script tag
    cdn_pattern = re.compile(
        r'<script[^>]*src="'
        + re.escape(plotly_cdn_url())
        + r'"[^>]*integrity="sha256-[A-Za-z0-9+/=]+"[^>]*>'
    )
    match = cdn_pattern.search(html_output)
    assert match is not None, "CDN script tag with integrity attribute not found"


def test_outer_wrapper_carries_requested_dimensions(fig1):
    """
    Regression test for https://github.com/plotly/plotly.py/issues/5591.

    The outer wrapper div produced by ``to_html`` must carry the requested
    height/width so that percentage values propagate from a parent container
    down to the figure element. Without this, a default of ``height='100%'``
    collapses to zero (because the wrapper has no height) and plotly.js falls
    back to its hardcoded 450px, breaking any responsive layout.
    """
    html = pio.to_html(fig1, include_plotlyjs="cdn", full_html=False)

    wrapper_match = re.match(r'<div style="([^"]+)">', html)
    assert wrapper_match is not None, (
        "Outer wrapper div is missing inline style; responsive parents cannot "
        "propagate dimensions to the figure."
    )
    wrapper_style = wrapper_match.group(1)
    assert "height:100%" in wrapper_style
    assert "width:100%" in wrapper_style

    inner_match = re.search(
        r'<div id="[^"]+" class="plotly-graph-div" style="([^"]+)">',
        html,
    )
    assert inner_match is not None
    assert "height:100%" in inner_match.group(1)
    assert "width:100%" in inner_match.group(1)


def test_outer_wrapper_respects_explicit_pixel_dimensions(fig1):
    """Explicit pixel dimensions must reach the outer wrapper unchanged."""
    html = pio.to_html(
        fig1,
        include_plotlyjs="cdn",
        full_html=False,
        default_width=600,
        default_height=400,
    )

    wrapper_match = re.match(r'<div style="([^"]+)">', html)
    assert wrapper_match is not None
    wrapper_style = wrapper_match.group(1)
    assert "height:400px" in wrapper_style
    assert "width:600px" in wrapper_style


def test_cdn_integrity_hash_matches_bundled_content(fig1):
    """Test that the SRI hash in CDN script tag matches the bundled plotly.js content"""
    html_output = pio.to_html(fig1, include_plotlyjs="cdn")

    # Extract the integrity hash from the HTML output
    integrity_pattern = re.compile(r'integrity="(sha256-[A-Za-z0-9+/=]+)"')
    match = integrity_pattern.search(html_output)
    assert match is not None, "Integrity attribute not found"
    extracted_hash = match.group(1)

    # Generate expected hash from bundled content
    plotlyjs_content = get_plotlyjs()
    expected_hash = _generate_sri_hash(plotlyjs_content)

    # Verify they match
    assert extracted_hash == expected_hash, (
        f"Hash mismatch: expected {expected_hash}, got {extracted_hash}"
    )


@pytest.fixture
def animated_fig():
    return go.Figure(
        data=[go.Scatter(y=[1, 2])], frames=[go.Frame(data=[go.Scatter(y=[2, 1])])]
    )


@pytest.mark.parametrize("payload", [SCRIPT_BREAKOUT, ATTRIBUTE_BREAKOUT])
@pytest.mark.parametrize(
    "render",
    [
        lambda fig, _, payload: pio.to_html(
            fig, config={"toImageButtonOptions": {"filename": payload}}
        ),
        lambda _, animated_fig, payload: pio.to_html(
            animated_fig, animation_opts={"frame": {"redraw": payload}}
        ),
        lambda fig, _, payload: pio.to_html(fig, div_id=payload),
        lambda fig, _, payload: pio.to_html(fig, default_width=payload),
        lambda fig, _, payload: pio.to_html(
            {"data": [], "layout": {"height": payload}}, validate=False
        ),
        lambda fig, _, payload: plot(
            fig, output_type="div", image="png", image_filename=payload
        ),
    ],
    ids=[
        "config",
        "animation_opts",
        "div_id",
        "default_width",
        "layout_height",
        "image_filename",
    ],
)
def test_untrusted_strings_do_not_inject_html(fig1, animated_fig, render, payload):
    html = render(fig1, animated_fig, payload)

    assert _event_handlers(html) == []
    assert "img" not in [tag for tag, _ in _parse_elements(html)]


@pytest.mark.parametrize(
    "render",
    [
        lambda fig, payload: pio.to_html(
            fig,
            div_id=payload,
            post_script="document.getElementById('{plot_id}');",
        ),
        lambda fig, payload: plot(
            fig, output_type="div", image="png", image_filename=payload
        ),
    ],
    ids=["div_id", "image_filename"],
)
def test_untrusted_strings_do_not_break_out_of_js_strings(fig1, render):
    html = render(fig1, JS_STRING_BREAKOUT)

    assert not any(JS_STRING_BREAKOUT in body for body in _script_bodies(html))


def test_div_id_with_special_characters_is_preserved(fig1):
    html = pio.to_html(fig1, div_id=ATTRIBUTE_BREAKOUT)

    graph_divs = [
        attrs
        for tag, attrs in _parse_elements(html)
        if attrs.get("class") == "plotly-graph-div"
    ]
    assert [attrs["id"] for attrs in graph_divs] == [ATTRIBUTE_BREAKOUT]


@pytest.mark.parametrize("argument", ["include_plotlyjs", "include_mathjax"])
@pytest.mark.parametrize(
    "url",
    [
        f'x">{SCRIPT_BREAKOUT}.js',
        f"{ATTRIBUTE_BREAKOUT}.js",
        "https://example.com/lib.js?a=1&b=2.js",
    ],
    ids=["script_breakout", "attribute_breakout", "query_string"],
)
def test_script_urls_are_escaped_and_preserved(fig1, argument, url):
    html = pio.to_html(fig1, **{"include_plotlyjs": False, argument: url})

    assert _event_handlers(html) == []
    elements = _parse_elements(html)
    assert "img" not in [tag for tag, _ in elements]
    assert [attrs["src"] for tag, attrs in elements if "src" in attrs] == [url]


@pytest.mark.parametrize("div_id", [5, uuid.UUID(int=1)], ids=["int", "uuid"])
def test_non_string_div_id_is_converted_to_string(fig1, div_id):
    html = pio.to_html(fig1, div_id=div_id, post_script="use('{plot_id}');")

    assert f'<div id="{div_id}" class="plotly-graph-div"' in html
    assert f'document.getElementById("{div_id}")' in html
    assert f"use('{div_id}');" in html


@pytest.mark.parametrize("dimension", ["image_width", "image_height"])
def test_non_numeric_image_dimensions_are_rejected(fig1, dimension):
    with pytest.raises(ValueError):
        plot(fig1, output_type="div", image="png", **{dimension: "1);alert(1);//"})
