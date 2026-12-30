"""Generated from Smithy shape ``com.amazonaws.notifications#ManagedNotificationEvents``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_notifications.types.managed_notification_event_overview

ManagedNotificationEvents: TypeAlias = list[
    "capo_notifications.types.managed_notification_event_overview.ManagedNotificationEventOverview"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ManagedNotificationEvents:
    import capo_notifications.types.managed_notification_event_overview

    out: ManagedNotificationEvents = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_notifications.types.managed_notification_event_overview.deserialize_json(
                item
            )
        )
    return out
