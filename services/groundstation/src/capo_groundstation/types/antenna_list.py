"""Generated from Smithy shape ``com.amazonaws.groundstation#AntennaList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_groundstation.types.antenna_list_item

AntennaList: TypeAlias = list[
    "capo_groundstation.types.antenna_list_item.AntennaListItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AntennaList:
    import capo_groundstation.types.antenna_list_item

    out: AntennaList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_groundstation.types.antenna_list_item._deserialize_json(item))
    return out
