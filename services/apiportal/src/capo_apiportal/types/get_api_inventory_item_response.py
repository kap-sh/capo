"""Generated from Smithy shape ``com.amazonaws.apiportal#GetApiInventoryItemResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_apiportal.errors import DeserializationError

if TYPE_CHECKING:
    import capo_apiportal.types.api_inventory_item_detail


class GetApiInventoryItemResponse(TypedDict, closed=True):
    item: "capo_apiportal.types.api_inventory_item_detail.ApiInventoryItemDetail"
    """The details of the API inventory item."""


# --- restJson1 ser/de ---
def serialize_json(value: GetApiInventoryItemResponse) -> dict:
    out: dict = {}
    import capo_apiportal.types.api_inventory_item_detail

    out["item"] = capo_apiportal.types.api_inventory_item_detail.serialize_json(
        value["item"]
    )
    return out


def deserialize_json(data: dict) -> GetApiInventoryItemResponse:
    out: GetApiInventoryItemResponse = {}  # type: ignore[typeddict-item]
    if data.get("item") is not None:
        import capo_apiportal.types.api_inventory_item_detail

        out["item"] = capo_apiportal.types.api_inventory_item_detail.deserialize_json(
            data["item"]
        )
    else:
        raise DeserializationError("GetApiInventoryItemResponse.item required")
    return out
