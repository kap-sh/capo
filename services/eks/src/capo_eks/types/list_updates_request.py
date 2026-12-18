"""Generated from Smithy shape ``com.amazonaws.eks#ListUpdatesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.list_updates_request_max_results
    import capo_eks.types.string


class ListUpdatesRequest(TypedDict, closed=True):
    name: "capo_eks.types.string.String"
    """<p>The name of the Amazon EKS cluster to list updates for.</p>"""
    nodegroup_name: NotRequired["capo_eks.types.string.String"]
    """<p>The name of the Amazon EKS managed node group to list updates for.</p>"""
    addon_name: NotRequired["capo_eks.types.string.String"]
    """<p>The names of the installed add-ons that have available updates.</p>"""
    capability_name: NotRequired["capo_eks.types.string.String"]
    """<p>The name of the capability for which you want to list updates.</p>"""
    next_token: NotRequired["capo_eks.types.string.String"]
    """<p>The <code>nextToken</code> value returned from a previous paginated request, where <code>maxResults</code> was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the <code>nextToken</code> value. This value is null when there are no more results to return.</p> <note> <p>This token should be treated as an opaque identifier that is used only to retrieve the next items in a list and not for other programmatic purposes.</p> </note>"""
    max_results: NotRequired[
        "capo_eks.types.list_updates_request_max_results.ListUpdatesRequestMaxResults"
    ]
    """<p>The maximum number of results, returned in paginated output. You receive <code>maxResults</code> in a single page, along with a <code>nextToken</code> response element. You can see the remaining results of the initial request by sending another request with the returned <code>nextToken</code> value. This value can be between 1 and 100. If you don't use this parameter, 100 results and a <code>nextToken</code> value, if applicable, are returned.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListUpdatesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListUpdatesRequest:
    out: ListUpdatesRequest = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("nodegroupName") is not None:
        out["nodegroup_name"] = data["nodegroupName"]
    if data.get("addonName") is not None:
        out["addon_name"] = data["addonName"]
    if data.get("capabilityName") is not None:
        out["capability_name"] = data["capabilityName"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out
