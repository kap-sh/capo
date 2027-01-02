"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#DeliveryDestinations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.delivery_destination

DeliveryDestinations: TypeAlias = list[
    "capo_cloudwatch_logs.types.delivery_destination.DeliveryDestination"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DeliveryDestinations:
    import capo_cloudwatch_logs.types.delivery_destination

    out: DeliveryDestinations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch_logs.types.delivery_destination._deserialize_aws_json_1_1(
                item
            )
        )
    return out
