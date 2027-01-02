"""Generated from Smithy shape ``com.amazonaws.glue#DecimalColumnStatisticsData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.decimal_number
    import capo_glue.types.non_negative_long


class DecimalColumnStatisticsData(TypedDict, closed=True):
    minimum_value: NotRequired["capo_glue.types.decimal_number.DecimalNumber"]
    """<p>The lowest value in the column.</p>"""
    maximum_value: NotRequired["capo_glue.types.decimal_number.DecimalNumber"]
    """<p>The highest value in the column.</p>"""
    number_of_nulls: "capo_glue.types.non_negative_long.NonNegativeLong"
    """<p>The number of null values in the column.</p>"""
    number_of_distinct_values: "capo_glue.types.non_negative_long.NonNegativeLong"
    """<p>The number of distinct values in a column.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DecimalColumnStatisticsData) -> dict:
    out: dict = {}
    if "minimum_value" in value:
        import capo_glue.types.decimal_number

        out["MinimumValue"] = capo_glue.types.decimal_number._serialize_aws_json_1_1(
            value["minimum_value"]
        )
    if "maximum_value" in value:
        import capo_glue.types.decimal_number

        out["MaximumValue"] = capo_glue.types.decimal_number._serialize_aws_json_1_1(
            value["maximum_value"]
        )
    out["NumberOfNulls"] = value.get("number_of_nulls", 0)
    out["NumberOfDistinctValues"] = value.get("number_of_distinct_values", 0)
    return out


def _deserialize_aws_json_1_1(data: dict) -> DecimalColumnStatisticsData:
    out: DecimalColumnStatisticsData = {}  # type: ignore[typeddict-item]
    if data.get("MinimumValue") is not None:
        import capo_glue.types.decimal_number

        out["minimum_value"] = capo_glue.types.decimal_number._deserialize_aws_json_1_1(
            data["MinimumValue"]
        )
    if data.get("MaximumValue") is not None:
        import capo_glue.types.decimal_number

        out["maximum_value"] = capo_glue.types.decimal_number._deserialize_aws_json_1_1(
            data["MaximumValue"]
        )
    if data.get("NumberOfNulls") is not None:
        out["number_of_nulls"] = data["NumberOfNulls"]
    else:
        out["number_of_nulls"] = 0
    if data.get("NumberOfDistinctValues") is not None:
        out["number_of_distinct_values"] = data["NumberOfDistinctValues"]
    else:
        out["number_of_distinct_values"] = 0
    return out
