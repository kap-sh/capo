"""Generated from Smithy shape ``com.amazonaws.servicecatalogappregistry#ListAttributeGroupsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog_appregistry.types.max_results
    import capo_service_catalog_appregistry.types.next_token


class ListAttributeGroupsRequest(TypedDict, closed=True):
    next_token: NotRequired[
        "capo_service_catalog_appregistry.types.next_token.NextToken"
    ]
    """<p>The token to use to get the next page of results after a previous API call. </p>"""
    max_results: NotRequired[
        "capo_service_catalog_appregistry.types.max_results.MaxResults"
    ]
    """<p>The upper bound of the number of results to return (cannot exceed 25). If this parameter is omitted, it defaults to 25. This value is optional.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListAttributeGroupsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListAttributeGroupsRequest:
    out: ListAttributeGroupsRequest = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out
