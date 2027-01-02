"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#DescribeDeliveryDestinationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.delivery_destination_names
    import capo_cloudwatch_logs.types.describe_limit
    import capo_cloudwatch_logs.types.next_token


class DescribeDeliveryDestinationsRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_cloudwatch_logs.types.next_token.NextToken"]
    limit: NotRequired["capo_cloudwatch_logs.types.describe_limit.DescribeLimit"]
    """<p>Optionally specify the maximum number of delivery destinations to return in the response.</p>"""
    names: NotRequired[
        "capo_cloudwatch_logs.types.delivery_destination_names.DeliveryDestinationNames"
    ]
    """<p>An array of delivery destination names that filters the results to delivery destinations with any specified name.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeDeliveryDestinationsRequest) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "limit" in value:
        out["limit"] = value["limit"]
    if "names" in value:
        import capo_cloudwatch_logs.types.delivery_destination_names

        out["names"] = (
            capo_cloudwatch_logs.types.delivery_destination_names._serialize_aws_json_1_1(
                value["names"]
            )
        )
    return out
