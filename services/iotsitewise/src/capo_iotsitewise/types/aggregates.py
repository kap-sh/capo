"""Generated from Smithy shape ``com.amazonaws.iotsitewise#Aggregates``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.aggregated_double_value


class Aggregates(TypedDict, closed=True):
    average: NotRequired[
        "capo_iotsitewise.types.aggregated_double_value.AggregatedDoubleValue"
    ]
    """<p>The average (mean) value of the time series over a time interval window.</p>"""
    count: NotRequired[
        "capo_iotsitewise.types.aggregated_double_value.AggregatedDoubleValue"
    ]
    """<p>The count of data points in the time series over a time interval window.</p>"""
    maximum: NotRequired[
        "capo_iotsitewise.types.aggregated_double_value.AggregatedDoubleValue"
    ]
    """<p>The maximum value of the time series over a time interval window.</p>"""
    minimum: NotRequired[
        "capo_iotsitewise.types.aggregated_double_value.AggregatedDoubleValue"
    ]
    """<p>The minimum value of the time series over a time interval window.</p>"""
    sum: NotRequired[
        "capo_iotsitewise.types.aggregated_double_value.AggregatedDoubleValue"
    ]
    """<p>The sum of the time series over a time interval window.</p>"""
    standard_deviation: NotRequired[
        "capo_iotsitewise.types.aggregated_double_value.AggregatedDoubleValue"
    ]
    """<p>The standard deviation of the time series over a time interval window.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Aggregates:
    out: Aggregates = {}  # type: ignore[typeddict-item]
    if data.get("average") is not None:
        out["average"] = float(data["average"])
    if data.get("count") is not None:
        out["count"] = float(data["count"])
    if data.get("maximum") is not None:
        out["maximum"] = float(data["maximum"])
    if data.get("minimum") is not None:
        out["minimum"] = float(data["minimum"])
    if data.get("sum") is not None:
        out["sum"] = float(data["sum"])
    if data.get("standardDeviation") is not None:
        out["standard_deviation"] = float(data["standardDeviation"])
    return out
