"""Generated from Smithy shape ``com.amazonaws.devopsguru#NotificationMessageTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_guru.types.notification_message_type

NotificationMessageTypes: TypeAlias = list[
    "capo_devops_guru.types.notification_message_type.NotificationMessageType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: NotificationMessageTypes) -> list:
    import capo_devops_guru.types.notification_message_type

    out: list = []
    for item in value:
        out.append(
            capo_devops_guru.types.notification_message_type._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> NotificationMessageTypes:
    import capo_devops_guru.types.notification_message_type

    out: NotificationMessageTypes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_devops_guru.types.notification_message_type._deserialize_json(item)
        )
    return out
