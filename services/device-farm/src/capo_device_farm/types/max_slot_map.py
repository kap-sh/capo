"""Generated from Smithy shape ``com.amazonaws.devicefarm#MaxSlotMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_device_farm.types.integer
    import capo_device_farm.types.string

MaxSlotMap: TypeAlias = dict[
    "capo_device_farm.types.string.String", "capo_device_farm.types.integer.Integer"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MaxSlotMap:
    out: MaxSlotMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
