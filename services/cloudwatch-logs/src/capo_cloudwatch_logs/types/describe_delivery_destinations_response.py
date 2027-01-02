"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#DescribeDeliveryDestinationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.delivery_destinations
    import capo_cloudwatch_logs.types.next_token


class DescribeDeliveryDestinationsResponse(TypedDict, closed=True):
    delivery_destinations: NotRequired[
        "capo_cloudwatch_logs.types.delivery_destinations.DeliveryDestinations"
    ]
    """<p>An array of structures. Each structure contains information about one delivery destination in the account.</p>"""
    next_token: NotRequired["capo_cloudwatch_logs.types.next_token.NextToken"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeDeliveryDestinationsResponse:
    out: DescribeDeliveryDestinationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("deliveryDestinations") is not None:
        import capo_cloudwatch_logs.types.delivery_destinations

        out["delivery_destinations"] = (
            capo_cloudwatch_logs.types.delivery_destinations._deserialize_aws_json_1_1(
                data["deliveryDestinations"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
