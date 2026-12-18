"""Generated from Smithy shape ``com.amazonaws.location#ListGeofencesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_location.types.large_token
    import capo_location.types.resource_name


class ListGeofencesRequest(TypedDict, closed=True):
    collection_name: "capo_location.types.resource_name.ResourceName"
    """<p>The name of the geofence collection storing the list of geofences.</p>"""
    next_token: NotRequired["capo_location.types.large_token.LargeToken"]
    """<p>The pagination token specifying which page of results to return in the response. If no token is provided, the default page is the first page. </p> <p>Default value: <code>null</code> </p>"""
    max_results: NotRequired["int"]
    """<p>An optional limit for the number of geofences returned in a single call. </p> <p>Default value: <code>100</code> </p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListGeofencesRequest) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out


def deserialize_json(data: dict) -> ListGeofencesRequest:
    out: ListGeofencesRequest = {}  # type: ignore[typeddict-item]
    if data.get("CollectionName") is not None:
        out["collection_name"] = data["CollectionName"]
    else:
        out["collection_name"] = ""
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    return out
