"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#NotificationConfigurationListDefinition``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.notification_configuration_summary

NotificationConfigurationListDefinition: TypeAlias = list[
    "capo_iot_managed_integrations.types.notification_configuration_summary.NotificationConfigurationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NotificationConfigurationListDefinition:
    import capo_iot_managed_integrations.types.notification_configuration_summary

    out: NotificationConfigurationListDefinition = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot_managed_integrations.types.notification_configuration_summary._deserialize_json(
                item
            )
        )
    return out
