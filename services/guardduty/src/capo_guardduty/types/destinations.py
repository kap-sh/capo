"""Generated from Smithy shape ``com.amazonaws.guardduty#Destinations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.destination

Destinations: TypeAlias = list["capo_guardduty.types.destination.Destination"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Destinations:
    import capo_guardduty.types.destination

    out: Destinations = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.destination._deserialize_json(item))
    return out
