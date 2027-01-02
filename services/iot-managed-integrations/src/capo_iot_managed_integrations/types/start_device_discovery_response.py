"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#StartDeviceDiscoveryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.device_discovery_id
    import capo_iot_managed_integrations.types.discovery_started_at


class StartDeviceDiscoveryResponse(TypedDict, closed=True):
    id: NotRequired[
        "capo_iot_managed_integrations.types.device_discovery_id.DeviceDiscoveryId"
    ]
    """<p>The id of the device discovery job request.</p>"""
    started_at: NotRequired[
        "capo_iot_managed_integrations.types.discovery_started_at.DiscoveryStartedAt"
    ]
    """<p>The timestamp value for the start time of the device discovery.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartDeviceDiscoveryResponse:
    out: StartDeviceDiscoveryResponse = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("StartedAt") is not None:
        import capo_iot_managed_integrations.types.discovery_started_at

        out["started_at"] = (
            capo_iot_managed_integrations.types.discovery_started_at._deserialize_json(
                data["StartedAt"]
            )
        )
    return out
