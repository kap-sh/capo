"""Generated from Smithy shape ``com.amazonaws.notifications#ManagedNotificationChildEvents``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_notifications.types.managed_notification_child_event_overview

ManagedNotificationChildEvents: TypeAlias = list[
    "capo_notifications.types.managed_notification_child_event_overview.ManagedNotificationChildEventOverview"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ManagedNotificationChildEvents:
    import capo_notifications.types.managed_notification_child_event_overview

    out: ManagedNotificationChildEvents = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_notifications.types.managed_notification_child_event_overview._deserialize_json(
                item
            )
        )
    return out
