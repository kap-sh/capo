"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#EventBusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.event_bus

EventBusList: TypeAlias = list["capo_cloudwatch_events.types.event_bus.EventBus"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EventBusList:
    import capo_cloudwatch_events.types.event_bus

    out: EventBusList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch_events.types.event_bus._deserialize_aws_json_1_1(item)
        )
    return out
