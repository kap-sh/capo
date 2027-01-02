"""Generated from Smithy shape ``com.amazonaws.notifications#NotificationEvents``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_notifications.types.notification_event_overview

NotificationEvents: TypeAlias = list[
    "capo_notifications.types.notification_event_overview.NotificationEventOverview"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NotificationEvents:
    import capo_notifications.types.notification_event_overview

    out: NotificationEvents = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_notifications.types.notification_event_overview._deserialize_json(item)
        )
    return out
