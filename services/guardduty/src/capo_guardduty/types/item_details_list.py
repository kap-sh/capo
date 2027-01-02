"""Generated from Smithy shape ``com.amazonaws.guardduty#ItemDetailsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.item_details

ItemDetailsList: TypeAlias = list["capo_guardduty.types.item_details.ItemDetails"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ItemDetailsList:
    import capo_guardduty.types.item_details

    out: ItemDetailsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.item_details._deserialize_json(item))
    return out
