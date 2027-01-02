"""Generated from Smithy shape ``com.amazonaws.mediastoredata#ListItemsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediastore_data.types.item_list
    import capo_mediastore_data.types.pagination_token


class ListItemsResponse(TypedDict, closed=True):
    items: NotRequired["capo_mediastore_data.types.item_list.ItemList"]
    """<p>The metadata entries for the folders and objects at the requested path.</p>"""
    next_token: NotRequired[
        "capo_mediastore_data.types.pagination_token.PaginationToken"
    ]
    """<p>The token that can be used in a request to view the next set of results. For example, you submit a <code>ListItems</code> request that matches 2,000 items with <code>MaxResults</code> set at 500. The service returns the first batch of results (up to 500) and a <code>NextToken</code> value that can be used to fetch the next batch of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListItemsResponse:
    out: ListItemsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Items") is not None:
        import capo_mediastore_data.types.item_list

        out["items"] = capo_mediastore_data.types.item_list._deserialize_json(
            data["Items"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
