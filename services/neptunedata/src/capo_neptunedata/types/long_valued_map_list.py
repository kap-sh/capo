"""Generated from Smithy shape ``com.amazonaws.neptunedata#LongValuedMapList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_neptunedata.types.long_valued_map

LongValuedMapList: TypeAlias = list[
    "capo_neptunedata.types.long_valued_map.LongValuedMap"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LongValuedMapList:
    import capo_neptunedata.types.long_valued_map

    out: LongValuedMapList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_neptunedata.types.long_valued_map._deserialize_json(item))
    return out
