"""Generated from Smithy shape ``com.amazonaws.devicefarm#Devices``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_device_farm.types.device

Devices: TypeAlias = list["capo_device_farm.types.device.Device"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Devices:
    import capo_device_farm.types.device

    out: Devices = []
    for item in data:
        if item is None:
            continue
        out.append(capo_device_farm.types.device._deserialize_aws_json_1_1(item))
    return out
