"""Generated from Smithy shape ``com.amazonaws.notifications#NotificationHubs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_notifications.types.notification_hub_overview

NotificationHubs: TypeAlias = list[
    "capo_notifications.types.notification_hub_overview.NotificationHubOverview"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NotificationHubs:
    import capo_notifications.types.notification_hub_overview

    out: NotificationHubs = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_notifications.types.notification_hub_overview._deserialize_json(item)
        )
    return out
