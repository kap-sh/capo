"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#ScheduledQueryDestinationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.scheduled_query_destination

ScheduledQueryDestinationList: TypeAlias = list[
    "capo_cloudwatch_logs.types.scheduled_query_destination.ScheduledQueryDestination"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ScheduledQueryDestinationList:
    import capo_cloudwatch_logs.types.scheduled_query_destination

    out: ScheduledQueryDestinationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch_logs.types.scheduled_query_destination._deserialize_aws_json_1_1(
                item
            )
        )
    return out
