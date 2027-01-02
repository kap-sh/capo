"""Generated from Smithy shape ``com.amazonaws.groundstation#EphemeridesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_groundstation.types.ephemeris_item

EphemeridesList: TypeAlias = list[
    "capo_groundstation.types.ephemeris_item.EphemerisItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EphemeridesList:
    import capo_groundstation.types.ephemeris_item

    out: EphemeridesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_groundstation.types.ephemeris_item._deserialize_json(item))
    return out
