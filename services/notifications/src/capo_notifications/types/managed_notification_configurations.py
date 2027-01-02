"""Generated from Smithy shape ``com.amazonaws.notifications#ManagedNotificationConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_notifications.types.managed_notification_configuration_structure

ManagedNotificationConfigurations: TypeAlias = list[
    "capo_notifications.types.managed_notification_configuration_structure.ManagedNotificationConfigurationStructure"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ManagedNotificationConfigurations:
    import capo_notifications.types.managed_notification_configuration_structure

    out: ManagedNotificationConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_notifications.types.managed_notification_configuration_structure._deserialize_json(
                item
            )
        )
    return out
