"""Generated from Smithy shape ``com.amazonaws.ioteventsdata#SnoozeAlarmActionRequests``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_events_data.types.snooze_alarm_action_request

SnoozeAlarmActionRequests: TypeAlias = list[
    "capo_iot_events_data.types.snooze_alarm_action_request.SnoozeAlarmActionRequest"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SnoozeAlarmActionRequests) -> list:
    import capo_iot_events_data.types.snooze_alarm_action_request

    out: list = []
    for item in value:
        out.append(
            capo_iot_events_data.types.snooze_alarm_action_request._serialize_json(item)
        )
    return out
