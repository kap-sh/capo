"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#DescribeDeliverySourcesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.delivery_sources
    import capo_cloudwatch_logs.types.next_token


class DescribeDeliverySourcesResponse(TypedDict, closed=True):
    delivery_sources: NotRequired[
        "capo_cloudwatch_logs.types.delivery_sources.DeliverySources"
    ]
    """<p>An array of structures. Each structure contains information about one delivery source in the account.</p>"""
    next_token: NotRequired["capo_cloudwatch_logs.types.next_token.NextToken"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeDeliverySourcesResponse:
    out: DescribeDeliverySourcesResponse = {}  # type: ignore[typeddict-item]
    if data.get("deliverySources") is not None:
        import capo_cloudwatch_logs.types.delivery_sources

        out["delivery_sources"] = (
            capo_cloudwatch_logs.types.delivery_sources._deserialize_aws_json_1_1(
                data["deliverySources"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
