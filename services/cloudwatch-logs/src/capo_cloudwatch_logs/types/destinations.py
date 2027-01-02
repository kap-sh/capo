"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#Destinations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.destination

Destinations: TypeAlias = list["capo_cloudwatch_logs.types.destination.Destination"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Destinations:
    import capo_cloudwatch_logs.types.destination

    out: Destinations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch_logs.types.destination._deserialize_aws_json_1_1(item)
        )
    return out
