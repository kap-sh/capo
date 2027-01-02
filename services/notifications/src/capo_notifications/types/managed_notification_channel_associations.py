"""Generated from Smithy shape ``com.amazonaws.notifications#ManagedNotificationChannelAssociations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_notifications.types.managed_notification_channel_association_summary

ManagedNotificationChannelAssociations: TypeAlias = list[
    "capo_notifications.types.managed_notification_channel_association_summary.ManagedNotificationChannelAssociationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ManagedNotificationChannelAssociations:
    import capo_notifications.types.managed_notification_channel_association_summary

    out: ManagedNotificationChannelAssociations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_notifications.types.managed_notification_channel_association_summary._deserialize_json(
                item
            )
        )
    return out
