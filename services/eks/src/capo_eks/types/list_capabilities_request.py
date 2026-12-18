"""Generated from Smithy shape ``com.amazonaws.eks#ListCapabilitiesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.list_capabilities_request_max_results
    import capo_eks.types.string


class ListCapabilitiesRequest(TypedDict, closed=True):
    cluster_name: "capo_eks.types.string.String"
    """<p>The name of the Amazon EKS cluster for which you want to list capabilities.</p>"""
    next_token: NotRequired["capo_eks.types.string.String"]
    """<p>The <code>nextToken</code> value returned from a previous paginated request, where <code>maxResults</code> was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the <code>nextToken</code> value. This value is null when there are no more results to return.</p>"""
    max_results: NotRequired[
        "capo_eks.types.list_capabilities_request_max_results.ListCapabilitiesRequestMaxResults"
    ]
    """<p>The maximum number of results to return in a single call. To retrieve the remaining results, make another call with the returned <code>nextToken</code> value. If you don't specify a value, the default is 100 results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListCapabilitiesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListCapabilitiesRequest:
    out: ListCapabilitiesRequest = {}  # type: ignore[typeddict-item]
    if data.get("clusterName") is not None:
        out["cluster_name"] = data["clusterName"]
    else:
        out["cluster_name"] = ""
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out
