"""
Tests for the pure string and utility helpers in _plotly_utils.utils.

These functions have no external dependencies and back the "did you mean"
suggestions and path-parsing used in validator error messages. The expected
values below were taken from the function docstrings and confirmed against the
actual output.
"""

import pytest

from _plotly_utils.utils import (
    chomp_empty_strings,
    display_string_positions,
    find_closest_string,
    is_skipped_key,
    levenshtein,
    split_multichar,
    split_string_positions,
    _natural_sort_strings,
    PlotlyJSONEncoder,
    _copy_dicts_only,
    convert_to_base64,
)


@pytest.mark.parametrize(
    "s1,s2,expected",
    [
        ("kitten", "sitting", 3),
        ("", "abc", 3),
        ("abc", "", 3),
        ("abc", "abc", 0),
        ("flaw", "lawn", 2),
    ],
)
def test_levenshtein_distance(s1, s2, expected):
    assert levenshtein(s1, s2) == expected


def test_levenshtein_is_symmetric():
    assert levenshtein("kitten", "sitting") == levenshtein("sitting", "kitten")


def test_find_closest_string_exact_match():
    assert find_closest_string("range", ["rang", "range", "orange"]) == "range"


def test_find_closest_string_picks_nearest():
    assert find_closest_string("colour", ["color", "colored", "scale"]) == "color"


def test_find_closest_string_ties_break_lexicographically():
    # "ac" and "ad" are both distance 1 from "ab"; the lexicographically
    # smaller one wins regardless of input order.
    assert find_closest_string("ab", ["ad", "ac", "xy"]) == "ac"


def test_split_multichar_splits_on_every_char():
    ss = ["a.string[0].with_separators"]
    assert split_multichar(ss, list(".[]_")) == [
        "a",
        "string",
        "0",
        "",
        "with",
        "separators",
    ]


def test_split_multichar_no_chars_returns_input():
    assert split_multichar(["abc"], []) == ["abc"]


def test_split_string_positions():
    ss = split_multichar(["a.string[0].with_separators"], list(".[]_"))
    assert split_string_positions(ss) == [0, 2, 9, 11, 12, 17]


def test_display_string_positions_single_index():
    p = [0, 2, 9, 11, 12, 17]
    assert display_string_positions(p, 4) == "            ^"


def test_display_string_positions_offset_length_char_no_trim():
    p = [0, 2, 9, 11, 12, 17]
    assert (
        display_string_positions(p, 4, offset=1, length=3, char="~", trim=False)
        == "             ~~~      "
    )


def test_display_string_positions_all_indices():
    p = [0, 2, 9, 11, 12, 17]
    assert display_string_positions(p) == "^ ^      ^ ^^    ^"


@pytest.mark.parametrize(
    "strings,expected",
    [
        ([], []),
        ([""], [""]),
        (["", ""], ["_"]),
        (["", "", "", ""], ["___"]),
        (["hey", "", "why", "", "", "whoa", "", ""], ["hey_", "why__", "whoa__"]),
        (["", "hi", "", "I'm", "bob", "", ""], ["_", "hi_", "I'm", "bob__"]),
        (["hi", "i'm", "a", "good", "string"], ["hi", "i'm", "a", "good", "string"]),
    ],
)
def test_chomp_empty_strings(strings, expected):
    assert chomp_empty_strings(strings, "_") == expected


def test_chomp_empty_strings_reverse():
    strings = ["", "hi", "", "I'm", "bob", "", ""]
    assert chomp_empty_strings(strings, "_", reverse=True) == [
        "_hi",
        "_I'm",
        "bob",
        "__",
    ]


@pytest.mark.parametrize("key", ["geojson", "layer", "layers", "range"])
def test_is_skipped_key_true(key):
    assert is_skipped_key(key) is True


@pytest.mark.parametrize("key", ["x", "y", "geo", "Range", ""])
def test_is_skipped_key_false(key):
    assert is_skipped_key(key) is False


def test_natural_sort_strings_orders_numbers_naturally():
    assert _natural_sort_strings(["x10", "x2", "x1"]) == ["x1", "x2", "x10"]


def test_natural_sort_strings_reverse():
    assert _natural_sort_strings(["x10", "x2", "x1"], reverse=True) == [
        "x10",
        "x2",
        "x1",
    ]


def test_plotly_json_encoder_datetime_fast_path():
    import datetime
    import json

    # Exact datetime/date objects take the isoformat fast path in default()
    assert (
        json.dumps(datetime.datetime(2024, 1, 1, 12, 30), cls=PlotlyJSONEncoder)
        == '"2024-01-01T12:30:00"'
    )
    assert (
        json.dumps(datetime.date(2024, 1, 1), cls=PlotlyJSONEncoder) == '"2024-01-01"'
    )


def test_convert_to_base64_skips_lists_of_scalars():
    import base64
    import datetime

    import numpy as np

    # A list of scalars is left alone (and skipped without a per-element
    # walk), but a dict nested inside a list still gets its arrays
    # converted to typed-array specs.
    dates = [datetime.datetime(2024, 1, 1)] * 10
    obj = {"x": dates, "y": [1.0, 2.0]}
    convert_to_base64(obj)
    assert obj["x"] is dates
    assert obj["y"] == [1.0, 2.0]

    arr = np.array([1.0, 2.0, 3.0])
    obj2 = {"traces": [{"x": arr}]}
    convert_to_base64(obj2)
    spec = obj2["traces"][0]["x"]
    assert spec["dtype"] == "f8"
    assert np.frombuffer(base64.b64decode(spec["bdata"]), dtype="<f8").tolist() == [
        1.0,
        2.0,
        3.0,
    ]


def test_copy_dicts_only_copies_dicts_shares_scalar_lists():
    xs = [1, 2, 3]
    inner = {"a": xs}
    obj = {"data": [inner], "plain": xs}
    copied = _copy_dicts_only(obj)
    assert copied == obj
    assert copied is not obj
    assert copied["data"][0] is not inner  # dicts are copied ...
    assert copied["data"][0]["a"] is xs  # ... scalar lists are shared
    assert copied["plain"] is xs
    # Assigning into the copy leaves the original untouched
    copied["data"][0]["a"] = "changed"
    assert inner == {"a": xs}
