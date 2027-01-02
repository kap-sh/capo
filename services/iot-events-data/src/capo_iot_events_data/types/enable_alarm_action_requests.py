"""Generated from Smithy shape ``com.amazonaws.ioteventsdata#EnableAlarmActionRequests``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_events_data.types.enable_alarm_action_request

EnableAlarmActionRequests: TypeAlias = list[
    "capo_iot_events_data.types.enable_alarm_action_request.EnableAlarmActionRequest"
]


# --- restJson1 ser/de ---
def _serialize_json(value: EnableAlarmActionRequests) -> list:
    import capo_iot_events_data.types.enable_alarm_action_request

    out: list = []
    for item in value:
        out.append(
            capo_iot_events_data.types.enable_alarm_action_request._serialize_json(item)
        )
    return out
