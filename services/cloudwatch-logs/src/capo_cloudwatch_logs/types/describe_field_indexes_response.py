"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#DescribeFieldIndexesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.field_indexes
    import capo_cloudwatch_logs.types.next_token


class DescribeFieldIndexesResponse(TypedDict, closed=True):
    field_indexes: NotRequired["capo_cloudwatch_logs.types.field_indexes.FieldIndexes"]
    """<p>An array containing the field index information.</p>"""
    next_token: NotRequired["capo_cloudwatch_logs.types.next_token.NextToken"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeFieldIndexesResponse:
    out: DescribeFieldIndexesResponse = {}  # type: ignore[typeddict-item]
    if data.get("fieldIndexes") is not None:
        import capo_cloudwatch_logs.types.field_indexes

        out["field_indexes"] = (
            capo_cloudwatch_logs.types.field_indexes._deserialize_aws_json_1_1(
                data["fieldIndexes"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
