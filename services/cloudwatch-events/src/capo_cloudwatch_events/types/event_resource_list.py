"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#EventResourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.event_resource

EventResourceList: TypeAlias = list[
    "capo_cloudwatch_events.types.event_resource.EventResource"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EventResourceList) -> list:
    return list(value)
