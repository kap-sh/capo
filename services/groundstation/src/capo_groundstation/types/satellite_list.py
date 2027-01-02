"""Generated from Smithy shape ``com.amazonaws.groundstation#SatelliteList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_groundstation.types.satellite_list_item

SatelliteList: TypeAlias = list[
    "capo_groundstation.types.satellite_list_item.SatelliteListItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SatelliteList:
    import capo_groundstation.types.satellite_list_item

    out: SatelliteList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_groundstation.types.satellite_list_item._deserialize_json(item))
    return out
