"""Generated from Smithy shape ``com.amazonaws.notifications#NotificationEventAttachmentList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_notifications.types.notification_event_attachment

NotificationEventAttachmentList: TypeAlias = list[
    "capo_notifications.types.notification_event_attachment.NotificationEventAttachment"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NotificationEventAttachmentList:
    import capo_notifications.types.notification_event_attachment

    out: NotificationEventAttachmentList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_notifications.types.notification_event_attachment._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: NotificationEventAttachmentList) -> list[Any]:
    import capo_notifications.types.notification_event_attachment

    return [
        capo_notifications.types.notification_event_attachment._redact_sensitive(item)
        for item in value
    ]
