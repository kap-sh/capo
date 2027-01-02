"""Generated from Smithy shape ``com.amazonaws.notifications#NotificationConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_notifications.types.notification_configuration_structure

NotificationConfigurations: TypeAlias = list[
    "capo_notifications.types.notification_configuration_structure.NotificationConfigurationStructure"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NotificationConfigurations:
    import capo_notifications.types.notification_configuration_structure

    out: NotificationConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_notifications.types.notification_configuration_structure._deserialize_json(
                item
            )
        )
    return out
