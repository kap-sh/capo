"""Generated from Smithy shape ``com.amazonaws.cloudextensions#CapabilityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudextensions.types.capability

CapabilityList: TypeAlias = list["capo_cloudextensions.types.capability.Capability"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CapabilityList:
    import capo_cloudextensions.types.capability

    out: CapabilityList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudextensions.types.capability._deserialize_json(item))
    return out
