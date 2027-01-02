"""Generated from Smithy shape ``com.amazonaws.timestreamquery#QueryTemporalRangeMax``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_timestream_query.types.amazon_resource_name
    import capo_timestream_query.types.long


class QueryTemporalRangeMax(TypedDict, closed=True):
    value: "capo_timestream_query.types.long.Long"
    """<p>The maximum duration in nanoseconds between the start and end of the query.</p>"""
    table_arn: NotRequired[
        "capo_timestream_query.types.amazon_resource_name.AmazonResourceName"
    ]
    """<p>The Amazon Resource Name (ARN) of the table which is queried with the largest time range.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> QueryTemporalRangeMax:
    out: QueryTemporalRangeMax = {}  # type: ignore[typeddict-item]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    else:
        out["value"] = 0
    if data.get("TableArn") is not None:
        out["table_arn"] = data["TableArn"]
    return out
