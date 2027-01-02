"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#LocationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_accessanalyzer.types.location

LocationList: TypeAlias = list["capo_accessanalyzer.types.location.Location"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LocationList:
    import capo_accessanalyzer.types.location

    out: LocationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_accessanalyzer.types.location._deserialize_json(item))
    return out
