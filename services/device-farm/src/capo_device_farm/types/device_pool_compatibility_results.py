"""Generated from Smithy shape ``com.amazonaws.devicefarm#DevicePoolCompatibilityResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_device_farm.types.device_pool_compatibility_result

DevicePoolCompatibilityResults: TypeAlias = list[
    "capo_device_farm.types.device_pool_compatibility_result.DevicePoolCompatibilityResult"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DevicePoolCompatibilityResults:
    import capo_device_farm.types.device_pool_compatibility_result

    out: DevicePoolCompatibilityResults = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_device_farm.types.device_pool_compatibility_result._deserialize_aws_json_1_1(
                item
            )
        )
    return out
