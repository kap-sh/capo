"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#DescribeDeliveriesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.deliveries
    import capo_cloudwatch_logs.types.next_token


class DescribeDeliveriesResponse(TypedDict, closed=True):
    deliveries: NotRequired["capo_cloudwatch_logs.types.deliveries.Deliveries"]
    """<p>An array of structures. Each structure contains information about one delivery in the account.</p>"""
    next_token: NotRequired["capo_cloudwatch_logs.types.next_token.NextToken"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeDeliveriesResponse:
    out: DescribeDeliveriesResponse = {}  # type: ignore[typeddict-item]
    if data.get("deliveries") is not None:
        import capo_cloudwatch_logs.types.deliveries

        out["deliveries"] = (
            capo_cloudwatch_logs.types.deliveries._deserialize_aws_json_1_1(
                data["deliveries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
