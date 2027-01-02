"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#DeviceDiscoverySummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.device_discovery_id
    import capo_iot_managed_integrations.types.device_discovery_status
    import capo_iot_managed_integrations.types.discovery_type


class DeviceDiscoverySummary(TypedDict, closed=True):
    id: NotRequired[
        "capo_iot_managed_integrations.types.device_discovery_id.DeviceDiscoveryId"
    ]
    """<p>The unique identifier of the device discovery job.</p>"""
    discovery_type: NotRequired[
        "capo_iot_managed_integrations.types.discovery_type.DiscoveryType"
    ]
    """<p>The type of discovery process used to find devices.</p>"""
    status: NotRequired[
        "capo_iot_managed_integrations.types.device_discovery_status.DeviceDiscoveryStatus"
    ]
    """<p>The current status of the device discovery job.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeviceDiscoverySummary:
    out: DeviceDiscoverySummary = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("DiscoveryType") is not None:
        import capo_iot_managed_integrations.types.discovery_type

        out["discovery_type"] = (
            capo_iot_managed_integrations.types.discovery_type._deserialize_json(
                data["DiscoveryType"]
            )
        )
    if data.get("Status") is not None:
        import capo_iot_managed_integrations.types.device_discovery_status

        out["status"] = (
            capo_iot_managed_integrations.types.device_discovery_status._deserialize_json(
                data["Status"]
            )
        )
    return out
