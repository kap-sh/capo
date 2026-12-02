"""Generated from Smithy shape ``com.amazonaws.backupexternal#NotificationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup_external.types.notification

NotificationList: TypeAlias = list[
    "capo_backup_external.types.notification.Notification"
]


# --- restJson1 ser/de ---
def serialize_json(value: NotificationList) -> list:
    import capo_backup_external.types.notification

    out: list = []
    for item in value:
        out.append(capo_backup_external.types.notification.serialize_json(item))
    return out


def deserialize_json(data: list) -> NotificationList:
    import capo_backup_external.types.notification

    out: NotificationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_backup_external.types.notification.deserialize_json(item))
    return out
