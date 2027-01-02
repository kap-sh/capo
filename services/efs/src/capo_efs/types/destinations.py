"""Generated from Smithy shape ``com.amazonaws.efs#Destinations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_efs.types.destination

Destinations: TypeAlias = list["capo_efs.types.destination.Destination"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Destinations:
    import capo_efs.types.destination

    out: Destinations = []
    for item in data:
        if item is None:
            continue
        out.append(capo_efs.types.destination._deserialize_json(item))
    return out
