"""Generated from Smithy shape ``com.amazonaws.glue#DoubleColumnStatisticsData``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.double
    import capo_glue.types.non_negative_long


class DoubleColumnStatisticsData(TypedDict, closed=True):
    minimum_value: "capo_glue.types.double.Double"
    """<p>The lowest value in the column.</p>"""
    maximum_value: "capo_glue.types.double.Double"
    """<p>The highest value in the column.</p>"""
    number_of_nulls: "capo_glue.types.non_negative_long.NonNegativeLong"
    """<p>The number of null values in the column.</p>"""
    number_of_distinct_values: "capo_glue.types.non_negative_long.NonNegativeLong"
    """<p>The number of distinct values in a column.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DoubleColumnStatisticsData) -> dict:
    out: dict = {}
    out["MinimumValue"] = (
        "NaN"
        if value.get("minimum_value", 0) != value.get("minimum_value", 0)
        else "Infinity"
        if value.get("minimum_value", 0) == float("inf")
        else "-Infinity"
        if value.get("minimum_value", 0) == float("-inf")
        else value.get("minimum_value", 0)
    )
    out["MaximumValue"] = (
        "NaN"
        if value.get("maximum_value", 0) != value.get("maximum_value", 0)
        else "Infinity"
        if value.get("maximum_value", 0) == float("inf")
        else "-Infinity"
        if value.get("maximum_value", 0) == float("-inf")
        else value.get("maximum_value", 0)
    )
    out["NumberOfNulls"] = value.get("number_of_nulls", 0)
    out["NumberOfDistinctValues"] = value.get("number_of_distinct_values", 0)
    return out


def _deserialize_aws_json_1_1(data: dict) -> DoubleColumnStatisticsData:
    out: DoubleColumnStatisticsData = {}  # type: ignore[typeddict-item]
    if data.get("MinimumValue") is not None:
        out["minimum_value"] = float(data["MinimumValue"])
    else:
        out["minimum_value"] = 0
    if data.get("MaximumValue") is not None:
        out["maximum_value"] = float(data["MaximumValue"])
    else:
        out["maximum_value"] = 0
    if data.get("NumberOfNulls") is not None:
        out["number_of_nulls"] = data["NumberOfNulls"]
    else:
        out["number_of_nulls"] = 0
    if data.get("NumberOfDistinctValues") is not None:
        out["number_of_distinct_values"] = data["NumberOfDistinctValues"]
    else:
        out["number_of_distinct_values"] = 0
    return out
