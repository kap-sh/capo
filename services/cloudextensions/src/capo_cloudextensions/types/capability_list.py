"""Generated from Smithy shape ``com.amazonaws.cloudextensions#CapabilityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudextensions.types.capability

CapabilityList: TypeAlias = list["capo_cloudextensions.types.capability.Capability"]


# --- restJson1 ser/de ---
def serialize_json(value: CapabilityList) -> list:
    import capo_cloudextensions.types.capability

    out: list = []
    for item in value:
        out.append(capo_cloudextensions.types.capability.serialize_json(item))
    return out


def deserialize_json(data: list) -> CapabilityList:
    import capo_cloudextensions.types.capability

    out: CapabilityList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudextensions.types.capability.deserialize_json(item))
    return out
