"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#DeviceTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.device_type

DeviceTypeList: TypeAlias = list[
    "capo_iot_managed_integrations.types.device_type.DeviceType"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DeviceTypeList:
    return [item for item in data if item is not None]
