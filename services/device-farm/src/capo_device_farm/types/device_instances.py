"""Generated from Smithy shape ``com.amazonaws.devicefarm#DeviceInstances``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_device_farm.types.device_instance

DeviceInstances: TypeAlias = list[
    "capo_device_farm.types.device_instance.DeviceInstance"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DeviceInstances:
    import capo_device_farm.types.device_instance

    out: DeviceInstances = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_device_farm.types.device_instance._deserialize_aws_json_1_1(item)
        )
    return out
