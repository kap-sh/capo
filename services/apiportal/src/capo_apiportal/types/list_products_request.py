"""Generated from Smithy shape ``com.amazonaws.apiportal#ListProductsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.managed_api_id
    import capo_apiportal.types.max_results
    import capo_apiportal.types.next_token
    import capo_apiportal.types.resource_owner


class ListProductsRequest(TypedDict, closed=True):
    max_results: NotRequired["capo_apiportal.types.max_results.MaxResults"]
    """The maximum number of results to return in one page, from 1 to 100."""
    next_token: NotRequired["capo_apiportal.types.next_token.NextToken"]
    """The pagination token returned by a previous call. Omit it to get the first page."""
    resource_owner: NotRequired["capo_apiportal.types.resource_owner.ResourceOwner"]
    """Whose products to return: `SELF` for your own, `OTHER_ACCOUNTS` for products shared with you, or `ALL`. Defaults to `ALL`, or to `SELF` when `managedApiId` is supplied."""
    managed_api_id: NotRequired["capo_apiportal.types.managed_api_id.ManagedApiId"]
    """Optional filter: when supplied, only Products this Managed API is associated with are returned."""


# --- restJson1 ser/de ---
def serialize_json(value: ListProductsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListProductsRequest:
    out: ListProductsRequest = {}  # type: ignore[typeddict-item]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("resourceOwner") is not None:
        import capo_apiportal.types.resource_owner

        out["resource_owner"] = capo_apiportal.types.resource_owner.deserialize_json(
            data["resourceOwner"]
        )
    if data.get("managedApiId") is not None:
        out["managed_api_id"] = data["managedApiId"]
    return out
