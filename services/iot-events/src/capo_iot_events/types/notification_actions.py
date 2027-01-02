"""Generated from Smithy shape ``com.amazonaws.iotevents#NotificationActions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_events.types.notification_action

NotificationActions: TypeAlias = list[
    "capo_iot_events.types.notification_action.NotificationAction"
]


# --- restJson1 ser/de ---
def _serialize_json(value: NotificationActions) -> list:
    import capo_iot_events.types.notification_action

    out: list = []
    for item in value:
        out.append(capo_iot_events.types.notification_action._serialize_json(item))
    return out


def _deserialize_json(data: list) -> NotificationActions:
    import capo_iot_events.types.notification_action

    out: NotificationActions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot_events.types.notification_action._deserialize_json(item))
    return out
