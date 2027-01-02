"""Generated from Smithy shape ``com.amazonaws.apiportal#ApiInventoryItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apiportal.types.api_inventory_item

ApiInventoryItemList: TypeAlias = list[
    "capo_apiportal.types.api_inventory_item.ApiInventoryItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ApiInventoryItemList:
    import capo_apiportal.types.api_inventory_item

    out: ApiInventoryItemList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_apiportal.types.api_inventory_item._deserialize_json(item))
    return out
