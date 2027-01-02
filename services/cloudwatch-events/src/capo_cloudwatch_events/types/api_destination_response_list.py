"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#ApiDestinationResponseList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.api_destination

ApiDestinationResponseList: TypeAlias = list[
    "capo_cloudwatch_events.types.api_destination.ApiDestination"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ApiDestinationResponseList:
    import capo_cloudwatch_events.types.api_destination

    out: ApiDestinationResponseList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch_events.types.api_destination._deserialize_aws_json_1_1(item)
        )
    return out
