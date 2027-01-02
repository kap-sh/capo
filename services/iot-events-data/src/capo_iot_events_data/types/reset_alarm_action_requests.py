"""Generated from Smithy shape ``com.amazonaws.ioteventsdata#ResetAlarmActionRequests``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_events_data.types.reset_alarm_action_request

ResetAlarmActionRequests: TypeAlias = list[
    "capo_iot_events_data.types.reset_alarm_action_request.ResetAlarmActionRequest"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResetAlarmActionRequests) -> list:
    import capo_iot_events_data.types.reset_alarm_action_request

    out: list = []
    for item in value:
        out.append(
            capo_iot_events_data.types.reset_alarm_action_request._serialize_json(item)
        )
    return out
