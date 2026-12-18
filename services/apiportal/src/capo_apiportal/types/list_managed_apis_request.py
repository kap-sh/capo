"""Generated from Smithy shape ``com.amazonaws.apiportal#ListManagedApisRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.max_results
    import capo_apiportal.types.next_token
    import capo_apiportal.types.product_id


class ListManagedApisRequest(TypedDict, closed=True):
    max_results: NotRequired["capo_apiportal.types.max_results.MaxResults"]
    """The maximum number of results to return in one page, from 1 to 100."""
    next_token: NotRequired["capo_apiportal.types.next_token.NextToken"]
    """The pagination token returned by a previous call. Omit it to get the first page."""
    product_id: NotRequired["capo_apiportal.types.product_id.ProductId"]
    """Optional filter: when supplied, only Managed APIs associated with this product are returned."""


# --- restJson1 ser/de ---
def serialize_json(value: ListManagedApisRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListManagedApisRequest:
    out: ListManagedApisRequest = {}  # type: ignore[typeddict-item]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("productId") is not None:
        out["product_id"] = data["productId"]
    return out
