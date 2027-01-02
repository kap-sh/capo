"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#DeviceDiscoveryListDefinition``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.device_discovery_summary

DeviceDiscoveryListDefinition: TypeAlias = list[
    "capo_iot_managed_integrations.types.device_discovery_summary.DeviceDiscoverySummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DeviceDiscoveryListDefinition:
    import capo_iot_managed_integrations.types.device_discovery_summary

    out: DeviceDiscoveryListDefinition = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot_managed_integrations.types.device_discovery_summary._deserialize_json(
                item
            )
        )
    return out
