"""Generated from Smithy shape ``com.amazonaws.devicefarm#DevicePools``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_device_farm.types.device_pool

DevicePools: TypeAlias = list["capo_device_farm.types.device_pool.DevicePool"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DevicePools:
    import capo_device_farm.types.device_pool

    out: DevicePools = []
    for item in data:
        if item is None:
            continue
        out.append(capo_device_farm.types.device_pool._deserialize_aws_json_1_1(item))
    return out
