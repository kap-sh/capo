"""Generated from Smithy shape ``com.amazonaws.apiportal#ListApiInventoryItemsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.api_inventory_item_list
    import capo_apiportal.types.next_token


class ListApiInventoryItemsResponse(TypedDict, closed=True):
    items: "capo_apiportal.types.api_inventory_item_list.ApiInventoryItemList"
    """The discovered APIs in this page of results."""
    next_token: NotRequired["capo_apiportal.types.next_token.NextToken"]
    """The token to pass in the next request to get the next page. Absent when there are no more results."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListApiInventoryItemsResponse:
    out: ListApiInventoryItemsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_apiportal.types.api_inventory_item_list

        out["items"] = capo_apiportal.types.api_inventory_item_list._deserialize_json(
            data["items"]
        )
    else:
        out["items"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
