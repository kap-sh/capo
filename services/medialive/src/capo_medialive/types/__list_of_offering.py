"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfOffering``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.offering

__listOfOffering: TypeAlias = list["capo_medialive.types.offering.Offering"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfOffering:
    import capo_medialive.types.offering

    out: __listOfOffering = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.offering._deserialize_json(item))
    return out
