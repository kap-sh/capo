"""Generated from Smithy shape ``com.amazonaws.controltower#TargetRegions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_controltower.types.region

TargetRegions: TypeAlias = list["capo_controltower.types.region.Region"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> TargetRegions:
    import capo_controltower.types.region

    out: TargetRegions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_controltower.types.region.deserialize_json(item))
    return out
