"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#DeliveryDestinationTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.delivery_destination_type

DeliveryDestinationTypes: TypeAlias = list[
    "capo_cloudwatch_logs.types.delivery_destination_type.DeliveryDestinationType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeliveryDestinationTypes) -> list:
    import capo_cloudwatch_logs.types.delivery_destination_type

    out: list = []
    for item in value:
        out.append(
            capo_cloudwatch_logs.types.delivery_destination_type._serialize_aws_json_1_1(
                item
            )
        )
    return out
