import sys
from . import version_skip


@version_skip
def test_lazy_imports():
    # plotly not imported yet
    assert "plotly" not in sys.modules

    # Import top-level plotly module
    import plotly

    assert "plotly" in sys.modules

    # Check that submodules are not auto-imported, but can be accessed using
    # attribute syntax
    submodules = ["graph_objs", "io", "types"]
    for m in submodules:
        module_str = "plotly." + m
        assert module_str not in sys.modules

        getattr(plotly, m)
        assert module_str in sys.modules

    # Check that constructing and serializing empty figure doesn't auto-import
    # nested graph objects
    plotly.graph_objects.Figure().to_json()
    submodules = [("layout", "title"), ("scatter", "marker"), ("scattergl", "marker")]
    for module_parts in submodules:
        module_str = "plotly.graph_objs." + ".".join(module_parts)
        assert module_str not in sys.modules

        # Use getattr to
        module = plotly.graph_objects
        for m in module_parts:
            module = getattr(module, m)

        assert module_str in sys.modules

    # Check that the generated types load only when one is first accessed
    assert "plotly.types._generated" not in sys.modules
    assert plotly.types.Color is str
    assert "plotly.types._generated" not in sys.modules
    assert "linear" in plotly.types.AxisType.__args__
    assert "plotly.types._generated" in sys.modules

    # Check that the generated graph object dicts load only when one is first accessed
    assert "plotly.types._generated._graph_object_dicts" not in sys.modules
    assert plotly.types.ScatterDict.__total__ is False
    assert "plotly.types._generated._graph_object_dicts" in sys.modules
