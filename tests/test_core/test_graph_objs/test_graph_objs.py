from unittest import TestCase
import warnings

import plotly.graph_objs as go


OLD_CLASS_NAMES = [
    "AngularAxis",
    "Annotation",
    "Annotations",
    "Bar",
    "Box",
    "ColorBar",
    "Contour",
    "Contours",
    "Data",
    "ErrorX",
    "ErrorY",
    "ErrorZ",
    "Figure",
    "Font",
    "Frame",
    "Frames",
    "Heatmap",
    "Histogram",
    "Histogram2d",
    "Histogram2dContour",
    "Layout",
    "Legend",
    "Line",
    "Margin",
    "Marker",
    "RadialAxis",
    "Scatter",
    "Scatter3d",
    "Scene",
    "Surface",
    "Trace",
    "XAxis",
    "XBins",
    "YAxis",
    "YBins",
    "ZAxis",
]


class TestBackwardsCompat(TestCase):
    def test_old_class_names(self):
        # these were all defined at one point, we want to maintain backwards
        # compat, so we basically just create a checkpoint with this test.

        for class_name in OLD_CLASS_NAMES:
            self.assertIsNotNone(getattr(go, class_name, None))

    def test_title_as_string_layout(self):
        """
        Prior to plotly.js 1.43.0 title properties were strings, in 1.43.0
        these title properties became compound objects with a text property.

        For backwards compatibility, we still need to support setting this
        title object as a string or number
        """
        layout_title_parents = [
            go.Layout(),
            go.layout.XAxis(),
            go.layout.YAxis(),
            go.layout.ternary.Aaxis(),
            go.layout.ternary.Baxis(),
            go.layout.ternary.Caxis(),
            go.layout.scene.XAxis(),
            go.layout.scene.YAxis(),
            go.layout.scene.ZAxis(),
            go.layout.polar.RadialAxis(),
            go.scatter.marker.ColorBar(),
            go.cone.ColorBar(),
        ]

        for obj in layout_title_parents:
            obj.title = "A title"

            self.assertEqual(obj.title.text, "A title")
            self.assertEqual(obj.to_plotly_json(), {"title": {"text": "A title"}})

            # And update
            obj.update(title="A title 2")
            self.assertEqual(obj.title.text, "A title 2")
            self.assertEqual(obj.to_plotly_json(), {"title": {"text": "A title 2"}})

            # Update title_font
            obj.update(title_font={"size": 23})
            self.assertEqual(obj.title.font.size, 23)
            self.assertEqual(
                obj.to_plotly_json(),
                {"title": {"text": "A title 2", "font": {"size": 23}}},
            )

        # Pie
        obj = go.Pie()
        obj.title = "A title"
        self.assertEqual(obj.title.text, "A title")
        self.assertEqual(
            obj.to_plotly_json(), {"title": {"text": "A title"}, "type": "pie"}
        )

        # And update
        obj.update(title="A title 2")
        self.assertEqual(obj.title.text, "A title 2")
        self.assertEqual(
            obj.to_plotly_json(), {"type": "pie", "title": {"text": "A title 2"}}
        )

        # Update title_font
        obj.update(title_font={"size": 23})
        self.assertEqual(obj.title.font.size, 23)
        self.assertEqual(
            obj.to_plotly_json(),
            {"type": "pie", "title": {"text": "A title 2", "font": {"size": 23}}},
        )

    def test_title_as_string_in_method_args(self):
        """
        Button and slider step args are passed to Plotly.restyle/relayout/update
        as they are, and plotly.js no longer accepts a string for a title,
        so string titles in them must be moved to title.text as well
        """
        relayout_args = {
            "title": "A title",
            "xaxis.title": "x title",
            "yaxis2.title": 2,
            "scene.zaxis.title": "z title",
            "yaxis": {"title": "y title", "range": [0, 1]},
            "xaxis2": {"title": {"text": "already text"}},
            "xaxis3.title.text": "already text",
            "yaxis3.title": {"text": "already text"},
            "xaxis.tickformat": ".2f",
        }
        expected = {
            "title.text": "A title",
            "xaxis.title.text": "x title",
            "yaxis2.title.text": 2,
            "scene.zaxis.title.text": "z title",
            "yaxis": {"title": {"text": "y title"}, "range": [0, 1]},
            "xaxis2": {"title": {"text": "already text"}},
            "xaxis3.title.text": "already text",
            "yaxis3.title": {"text": "already text"},
            "xaxis.tickformat": ".2f",
        }
        restyle_args = {"visible": [True, False], "marker.colorbar.title": "c"}
        expected_restyle = {"visible": [True, False], "marker.colorbar.title.text": "c"}

        button = go.layout.updatemenu.Button(
            method="update",
            args=[restyle_args, relayout_args, [0, 1]],
            args2=[{}, {"title": "Off"}],
        )
        self.assertEqual(button.args, (expected_restyle, expected, (0, 1)))
        self.assertEqual(button.args2, ({}, {"title.text": "Off"}))

        step = go.layout.slider.Step(method="relayout", args=[relayout_args])
        self.assertEqual(step.args, (expected,))

        # Also through a figure, and the caller's dicts are left unchanged
        fig = go.Figure(
            layout={
                "updatemenus": [
                    {"buttons": [{"method": "relayout", "args": [relayout_args]}]}
                ],
                "sliders": [
                    {"steps": [{"method": "relayout", "args": [relayout_args]}]}
                ],
            }
        )
        self.assertEqual(fig.layout.updatemenus[0].buttons[0].args, (expected,))
        self.assertEqual(fig.layout.sliders[0].steps[0].args, (expected,))
        self.assertEqual(relayout_args["title"], "A title")
        self.assertEqual(relayout_args["yaxis"], {"title": "y title", "range": [0, 1]})

        # meta is user data, so a title inside it stays a string
        button = go.layout.updatemenu.Button(
            method="update",
            args=[
                {"meta": {"title": "trace A"}},
                {
                    "title": "New",
                    "meta": {"title": "run A"},
                    "meta.title": "run B",
                    "meta[0].title": "run C",
                },
            ],
        )
        self.assertEqual(
            button.args,
            (
                {"meta": {"title": "trace A"}},
                {
                    "title.text": "New",
                    "meta": {"title": "run A"},
                    "meta.title": "run B",
                    "meta[0].title": "run C",
                },
            ),
        )
        step = go.layout.slider.Step(
            method="relayout", args=[{"title": "New", "meta": {"title": "run A"}}]
        )
        self.assertEqual(
            step.args, ({"title.text": "New", "meta": {"title": "run A"}},)
        )

        # Animate args (frame names and animation options) are not changed
        button = go.layout.updatemenu.Button(
            method="animate", args=[["title"], {"frame": {"duration": 0}}]
        )
        self.assertEqual(button.args, (("title",), {"frame": {"duration": 0}}))


class TestPop(TestCase):
    def setUp(self):
        self.layout = go.Layout(
            width=1000,
            title={"text": "the title", "font": {"size": 20}},
            annotations=[{}, {}],
            xaxis2={"range": [1, 2]},
        )

    def test_pop_valid_simple_prop(self):
        self.assertEqual(self.layout.width, 1000)
        self.assertEqual(self.layout.pop("width"), 1000)
        self.assertIsNone(self.layout.width)

    def test_pop_valid_compound_prop(self):
        val = self.layout.title
        self.assertEqual(self.layout.pop("title"), val)
        self.assertEqual(self.layout.title, go.layout.Title())

    def test_pop_valid_array_prop(self):
        val = self.layout.annotations
        self.assertEqual(self.layout.pop("annotations"), val)
        self.assertEqual(self.layout.annotations, ())

    def test_pop_valid_subplot_prop(self):
        val = self.layout.xaxis2
        self.assertEqual(self.layout.pop("xaxis2"), val)
        self.assertEqual(self.layout.xaxis2, go.layout.XAxis())

    def test_pop_invalid_prop_key_error(self):
        with self.assertRaises(KeyError):
            self.layout.pop("bogus")

    def test_pop_invalid_prop_with_default(self):
        self.assertEqual(self.layout.pop("bogus", 42), 42)


class TestDeprecationWarnings(TestCase):
    def test_no_warn_on_non_deprecated_traces(self):
        # This test will fail if any of the following traces emits a DeprecationWarning
        for trace_constructor in [
            go.Scatter,
            go.Bar,
            go.Scattermap,
            go.Densitymap,
            go.Choroplethmap,
        ]:
            with warnings.catch_warnings():
                warnings.simplefilter("error")
                _ = go.Figure([trace_constructor()])
