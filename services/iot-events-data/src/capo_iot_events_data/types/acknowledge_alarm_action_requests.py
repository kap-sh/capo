"""Generated from Smithy shape ``com.amazonaws.ioteventsdata#AcknowledgeAlarmActionRequests``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_events_data.types.acknowledge_alarm_action_request

AcknowledgeAlarmActionRequests: TypeAlias = list[
    "capo_iot_events_data.types.acknowledge_alarm_action_request.AcknowledgeAlarmActionRequest"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AcknowledgeAlarmActionRequests) -> list:
    import capo_iot_events_data.types.acknowledge_alarm_action_request

    out: list = []
    for item in value:
        out.append(
            capo_iot_events_data.types.acknowledge_alarm_action_request._serialize_json(
                item
            )
        )
    return out
