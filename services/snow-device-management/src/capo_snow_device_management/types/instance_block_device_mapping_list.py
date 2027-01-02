"""Generated from Smithy shape ``com.amazonaws.snowdevicemanagement#InstanceBlockDeviceMappingList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_snow_device_management.types.instance_block_device_mapping

InstanceBlockDeviceMappingList: TypeAlias = list[
    "capo_snow_device_management.types.instance_block_device_mapping.InstanceBlockDeviceMapping"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InstanceBlockDeviceMappingList:
    import capo_snow_device_management.types.instance_block_device_mapping

    out: InstanceBlockDeviceMappingList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_snow_device_management.types.instance_block_device_mapping._deserialize_json(
                item
            )
        )
    return out
