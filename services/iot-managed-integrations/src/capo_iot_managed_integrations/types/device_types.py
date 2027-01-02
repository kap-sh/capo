"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#DeviceTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.device_type

DeviceTypes: TypeAlias = list[
    "capo_iot_managed_integrations.types.device_type.DeviceType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DeviceTypes) -> list:
    return list(value)


def _deserialize_json(data: list) -> DeviceTypes:
    return [item for item in data if item is not None]
