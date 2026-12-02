"""Generated from Smithy shape ``com.amazonaws.apiportal#ListApiInventoryItemsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.api_inventory_filters
    import capo_apiportal.types.max_results
    import capo_apiportal.types.next_token


class ListApiInventoryItemsRequest(TypedDict, closed=True):
    filters: NotRequired[
        "capo_apiportal.types.api_inventory_filters.ApiInventoryFilters"
    ]
    """Filters that limit the results. Omit it to list every discovered API."""
    max_results: NotRequired["capo_apiportal.types.max_results.MaxResults"]
    """The maximum number of results to return in one page, from 1 to 100."""
    next_token: NotRequired["capo_apiportal.types.next_token.NextToken"]
    """The pagination token returned by a previous call. Omit it to get the first page."""


# --- restJson1 ser/de ---
def serialize_json(value: ListApiInventoryItemsRequest) -> dict:
    out: dict = {}
    if "filters" in value:
        import capo_apiportal.types.api_inventory_filters

        out["filters"] = capo_apiportal.types.api_inventory_filters.serialize_json(
            value["filters"]
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListApiInventoryItemsRequest:
    out: ListApiInventoryItemsRequest = {}  # type: ignore[typeddict-item]
    if data.get("filters") is not None:
        import capo_apiportal.types.api_inventory_filters

        out["filters"] = capo_apiportal.types.api_inventory_filters.deserialize_json(
            data["filters"]
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
