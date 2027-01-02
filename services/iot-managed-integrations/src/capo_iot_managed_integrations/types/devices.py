"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#Devices``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.device

Devices: TypeAlias = list["capo_iot_managed_integrations.types.device.Device"]


# --- restJson1 ser/de ---
def _serialize_json(value: Devices) -> list:
    import capo_iot_managed_integrations.types.device

    out: list = []
    for item in value:
        out.append(capo_iot_managed_integrations.types.device._serialize_json(item))
    return out


def _redact_sensitive(value: Devices) -> list[Any]:
    import capo_iot_managed_integrations.types.device

    return [
        capo_iot_managed_integrations.types.device._redact_sensitive(item)
        for item in value
    ]
