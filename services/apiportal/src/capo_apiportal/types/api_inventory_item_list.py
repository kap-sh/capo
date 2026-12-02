"""Generated from Smithy shape ``com.amazonaws.apiportal#ApiInventoryItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apiportal.types.api_inventory_item

ApiInventoryItemList: TypeAlias = list[
    "capo_apiportal.types.api_inventory_item.ApiInventoryItem"
]


# --- restJson1 ser/de ---
def serialize_json(value: ApiInventoryItemList) -> list:
    import capo_apiportal.types.api_inventory_item

    out: list = []
    for item in value:
        out.append(capo_apiportal.types.api_inventory_item.serialize_json(item))
    return out


def deserialize_json(data: list) -> ApiInventoryItemList:
    import capo_apiportal.types.api_inventory_item

    out: ApiInventoryItemList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_apiportal.types.api_inventory_item.deserialize_json(item))
    return out
