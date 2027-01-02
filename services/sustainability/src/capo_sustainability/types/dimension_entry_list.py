"""Generated from Smithy shape ``com.amazonaws.sustainability#DimensionEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sustainability.types.dimension_entry

DimensionEntryList: TypeAlias = list[
    "capo_sustainability.types.dimension_entry.DimensionEntry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DimensionEntryList:
    import capo_sustainability.types.dimension_entry

    out: DimensionEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sustainability.types.dimension_entry._deserialize_json(item))
    return out
