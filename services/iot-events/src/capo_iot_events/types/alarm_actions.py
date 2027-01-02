"""Generated from Smithy shape ``com.amazonaws.iotevents#AlarmActions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_events.types.alarm_action

AlarmActions: TypeAlias = list["capo_iot_events.types.alarm_action.AlarmAction"]


# --- restJson1 ser/de ---
def _serialize_json(value: AlarmActions) -> list:
    import capo_iot_events.types.alarm_action

    out: list = []
    for item in value:
        out.append(capo_iot_events.types.alarm_action._serialize_json(item))
    return out


def _deserialize_json(data: list) -> AlarmActions:
    import capo_iot_events.types.alarm_action

    out: AlarmActions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot_events.types.alarm_action._deserialize_json(item))
    return out
