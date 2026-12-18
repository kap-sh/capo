"""Generated from Smithy shape ``com.amazonaws.apiportal#ListProductApiPagesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.account_id
    import capo_apiportal.types.max_results
    import capo_apiportal.types.next_token
    import capo_apiportal.types.product_id


class ListProductApiPagesRequest(TypedDict, closed=True):
    product_id: "capo_apiportal.types.product_id.ProductId"
    """The identifier of the product."""
    next_token: NotRequired["capo_apiportal.types.next_token.NextToken"]
    """The pagination token returned by a previous call. Omit it to get the first page."""
    max_results: NotRequired["capo_apiportal.types.max_results.MaxResults"]
    """The maximum number of results to return in one page, from 1 to 100."""
    resource_owner_account_id: NotRequired["capo_apiportal.types.account_id.AccountId"]
    """The AWS account ID that owns the product. Supply it to read a product shared with you by another account. Omit it for products in your own account."""


# --- restJson1 ser/de ---
def serialize_json(value: ListProductApiPagesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListProductApiPagesRequest:
    out: ListProductApiPagesRequest = {}  # type: ignore[typeddict-item]
    if data.get("productId") is not None:
        out["product_id"] = data["productId"]
    else:
        out["product_id"] = ""
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("resourceOwnerAccountId") is not None:
        out["resource_owner_account_id"] = data["resourceOwnerAccountId"]
    return out
