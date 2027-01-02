"""Generated from Smithy shape ``com.amazonaws.iot#Statistics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.average
    import capo_iot.types.count
    import capo_iot.types.maximum
    import capo_iot.types.minimum
    import capo_iot.types.std_deviation
    import capo_iot.types.sum
    import capo_iot.types.sum_of_squares
    import capo_iot.types.variance


class Statistics(TypedDict, closed=True):
    count: "capo_iot.types.count.Count"
    """<p>The count of things that match the query string criteria and contain a valid aggregation field value.</p>"""
    average: NotRequired["capo_iot.types.average.Average"]
    """<p>The average of the aggregated field values.</p>"""
    sum: NotRequired["capo_iot.types.sum.Sum"]
    """<p>The sum of the aggregated field values.</p>"""
    minimum: NotRequired["capo_iot.types.minimum.Minimum"]
    """<p>The minimum aggregated field value.</p>"""
    maximum: NotRequired["capo_iot.types.maximum.Maximum"]
    """<p>The maximum aggregated field value.</p>"""
    sum_of_squares: NotRequired["capo_iot.types.sum_of_squares.SumOfSquares"]
    """<p>The sum of the squares of the aggregated field values.</p>"""
    variance: NotRequired["capo_iot.types.variance.Variance"]
    """<p>The variance of the aggregated field values.</p>"""
    std_deviation: NotRequired["capo_iot.types.std_deviation.StdDeviation"]
    """<p>The standard deviation of the aggregated field values.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Statistics:
    out: Statistics = {}  # type: ignore[typeddict-item]
    if data.get("count") is not None:
        out["count"] = data["count"]
    else:
        out["count"] = 0
    if data.get("average") is not None:
        out["average"] = float(data["average"])
    if data.get("sum") is not None:
        out["sum"] = float(data["sum"])
    if data.get("minimum") is not None:
        out["minimum"] = float(data["minimum"])
    if data.get("maximum") is not None:
        out["maximum"] = float(data["maximum"])
    if data.get("sumOfSquares") is not None:
        out["sum_of_squares"] = float(data["sumOfSquares"])
    if data.get("variance") is not None:
        out["variance"] = float(data["variance"])
    if data.get("stdDeviation") is not None:
        out["std_deviation"] = float(data["stdDeviation"])
    return out
