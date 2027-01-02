"""Generated from Smithy shape ``com.amazonaws.apiportal#ListProductApiPagesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.next_token
    import capo_apiportal.types.product_api_page_list


class ListProductApiPagesResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_apiportal.types.next_token.NextToken"]
    """The token to pass in the next request to get the next page. Absent when there are no more results."""
    items: "capo_apiportal.types.product_api_page_list.ProductApiPageList"
    """The API pages in this page of results."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListProductApiPagesResponse:
    out: ListProductApiPagesResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("items") is not None:
        import capo_apiportal.types.product_api_page_list

        out["items"] = capo_apiportal.types.product_api_page_list._deserialize_json(
            data["items"]
        )
    else:
        out["items"] = []
    return out
