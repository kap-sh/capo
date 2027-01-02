"""Generated from Smithy shape ``com.amazonaws.imagebuilder#InstanceBlockDeviceMappings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.instance_block_device_mapping

InstanceBlockDeviceMappings: TypeAlias = list[
    "capo_imagebuilder.types.instance_block_device_mapping.InstanceBlockDeviceMapping"
]


# --- restJson1 ser/de ---
def _serialize_json(value: InstanceBlockDeviceMappings) -> list:
    import capo_imagebuilder.types.instance_block_device_mapping

    out: list = []
    for item in value:
        out.append(
            capo_imagebuilder.types.instance_block_device_mapping._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> InstanceBlockDeviceMappings:
    import capo_imagebuilder.types.instance_block_device_mapping

    out: InstanceBlockDeviceMappings = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_imagebuilder.types.instance_block_device_mapping._deserialize_json(
                item
            )
        )
    return out
