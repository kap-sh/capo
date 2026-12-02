"""Generated from Smithy shape ``com.amazonaws.apiportal#ListProductsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.next_token
    import capo_apiportal.types.product_list


class ListProductsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_apiportal.types.next_token.NextToken"]
    """The token to pass in the next request to get the next page. Absent when there are no more results."""
    items: NotRequired["capo_apiportal.types.product_list.ProductList"]
    """The products in this page of results."""


# --- restJson1 ser/de ---
def serialize_json(value: ListProductsResponse) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "items" in value:
        import capo_apiportal.types.product_list

        out["items"] = capo_apiportal.types.product_list.serialize_json(value["items"])
    return out


def deserialize_json(data: dict) -> ListProductsResponse:
    out: ListProductsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("items") is not None:
        import capo_apiportal.types.product_list

        out["items"] = capo_apiportal.types.product_list.deserialize_json(data["items"])
    return out
