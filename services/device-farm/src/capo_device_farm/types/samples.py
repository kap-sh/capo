"""Generated from Smithy shape ``com.amazonaws.devicefarm#Samples``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_device_farm.types.sample

Samples: TypeAlias = list["capo_device_farm.types.sample.Sample"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Samples:
    import capo_device_farm.types.sample

    out: Samples = []
    for item in data:
        if item is None:
            continue
        out.append(capo_device_farm.types.sample._deserialize_aws_json_1_1(item))
    return out
