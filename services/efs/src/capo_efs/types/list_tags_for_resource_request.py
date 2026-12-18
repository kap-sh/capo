"""Generated from Smithy shape ``com.amazonaws.efs#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_efs.types.max_results
    import capo_efs.types.resource_id
    import capo_efs.types.token


class ListTagsForResourceRequest(TypedDict, closed=True):
    resource_id: "capo_efs.types.resource_id.ResourceId"
    """<p>Specifies the EFS resource you want to retrieve tags for. You can retrieve tags for EFS file systems and access points using this API endpoint.</p>"""
    max_results: NotRequired["capo_efs.types.max_results.MaxResults"]
    """<p>(Optional) Specifies the maximum number of tag objects to return in the response. The default value is 100.</p>"""
    next_token: NotRequired["capo_efs.types.token.Token"]
    """<p>(Optional) You can use <code>NextToken</code> in a subsequent request to fetch the next page of access point descriptions if the response payload was paginated.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListTagsForResourceRequest:
    out: ListTagsForResourceRequest = {}  # type: ignore[typeddict-item]
    if data.get("ResourceId") is not None:
        out["resource_id"] = data["ResourceId"]
    else:
        out["resource_id"] = ""
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
