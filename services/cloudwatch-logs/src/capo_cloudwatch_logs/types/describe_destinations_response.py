"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#DescribeDestinationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.destinations
    import capo_cloudwatch_logs.types.next_token


class DescribeDestinationsResponse(TypedDict, closed=True):
    destinations: NotRequired["capo_cloudwatch_logs.types.destinations.Destinations"]
    """<p>The destinations.</p>"""
    next_token: NotRequired["capo_cloudwatch_logs.types.next_token.NextToken"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeDestinationsResponse:
    out: DescribeDestinationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("destinations") is not None:
        import capo_cloudwatch_logs.types.destinations

        out["destinations"] = (
            capo_cloudwatch_logs.types.destinations._deserialize_aws_json_1_1(
                data["destinations"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
