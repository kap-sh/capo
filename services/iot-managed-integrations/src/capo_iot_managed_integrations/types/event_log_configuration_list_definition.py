"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#EventLogConfigurationListDefinition``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.event_log_configuration_summary

EventLogConfigurationListDefinition: TypeAlias = list[
    "capo_iot_managed_integrations.types.event_log_configuration_summary.EventLogConfigurationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EventLogConfigurationListDefinition:
    import capo_iot_managed_integrations.types.event_log_configuration_summary

    out: EventLogConfigurationListDefinition = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot_managed_integrations.types.event_log_configuration_summary._deserialize_json(
                item
            )
        )
    return out
