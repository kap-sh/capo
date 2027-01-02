"""Generated from Smithy shape ``com.amazonaws.devicefarm#Offerings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_device_farm.types.offering

Offerings: TypeAlias = list["capo_device_farm.types.offering.Offering"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Offerings:
    import capo_device_farm.types.offering

    out: Offerings = []
    for item in data:
        if item is None:
            continue
        out.append(capo_device_farm.types.offering._deserialize_aws_json_1_1(item))
    return out
