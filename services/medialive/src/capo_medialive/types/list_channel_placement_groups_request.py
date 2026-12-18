"""Generated from Smithy shape ``com.amazonaws.medialive#ListChannelPlacementGroupsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string
    import capo_medialive.types.max_results


class ListChannelPlacementGroupsRequest(TypedDict, closed=True):
    cluster_id: "capo_medialive.types.__string.__string"
    """The ID of the cluster"""
    max_results: NotRequired["capo_medialive.types.max_results.MaxResults"]
    """The maximum number of items to return."""
    next_token: NotRequired["capo_medialive.types.__string.__string"]
    """The token to retrieve the next page of results."""


# --- restJson1 ser/de ---
def serialize_json(value: ListChannelPlacementGroupsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListChannelPlacementGroupsRequest:
    out: ListChannelPlacementGroupsRequest = {}  # type: ignore[typeddict-item]
    if data.get("ClusterId") is not None:
        out["cluster_id"] = data["ClusterId"]
    else:
        out["cluster_id"] = ""
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
