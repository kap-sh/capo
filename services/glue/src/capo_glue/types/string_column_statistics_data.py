"""Generated from Smithy shape ``com.amazonaws.glue#StringColumnStatisticsData``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.non_negative_double
    import capo_glue.types.non_negative_long


class StringColumnStatisticsData(TypedDict, closed=True):
    maximum_length: "capo_glue.types.non_negative_long.NonNegativeLong"
    """<p>The size of the longest string in the column.</p>"""
    average_length: "capo_glue.types.non_negative_double.NonNegativeDouble"
    """<p>The average string length in the column.</p>"""
    number_of_nulls: "capo_glue.types.non_negative_long.NonNegativeLong"
    """<p>The number of null values in the column.</p>"""
    number_of_distinct_values: "capo_glue.types.non_negative_long.NonNegativeLong"
    """<p>The number of distinct values in a column.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StringColumnStatisticsData) -> dict:
    out: dict = {}
    out["MaximumLength"] = value.get("maximum_length", 0)
    out["AverageLength"] = (
        "NaN"
        if value.get("average_length", 0) != value.get("average_length", 0)
        else "Infinity"
        if value.get("average_length", 0) == float("inf")
        else "-Infinity"
        if value.get("average_length", 0) == float("-inf")
        else value.get("average_length", 0)
    )
    out["NumberOfNulls"] = value.get("number_of_nulls", 0)
    out["NumberOfDistinctValues"] = value.get("number_of_distinct_values", 0)
    return out


def _deserialize_aws_json_1_1(data: dict) -> StringColumnStatisticsData:
    out: StringColumnStatisticsData = {}  # type: ignore[typeddict-item]
    if data.get("MaximumLength") is not None:
        out["maximum_length"] = data["MaximumLength"]
    else:
        out["maximum_length"] = 0
    if data.get("AverageLength") is not None:
        out["average_length"] = float(data["AverageLength"])
    else:
        out["average_length"] = 0
    if data.get("NumberOfNulls") is not None:
        out["number_of_nulls"] = data["NumberOfNulls"]
    else:
        out["number_of_nulls"] = 0
    if data.get("NumberOfDistinctValues") is not None:
        out["number_of_distinct_values"] = data["NumberOfDistinctValues"]
    else:
        out["number_of_distinct_values"] = 0
    return out
