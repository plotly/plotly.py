from __future__ import annotations

from ..positive.generated import axis_type, calendar, dash, trace, trace_type


def literals_reject_unknown_members() -> None:
    axis_type("logarithmic")  # expect-error
    calendar("klingon")  # expect-error
    dash("dotted")  # expect-error
    trace_type("scattr")  # expect-error


def trace_rejects_non_traces() -> None:
    trace(object())  # expect-error
    trace("scatter")  # expect-error
