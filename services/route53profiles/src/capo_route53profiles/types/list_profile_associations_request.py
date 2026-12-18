"""Generated from Smithy shape ``com.amazonaws.route53profiles#ListProfileAssociationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53profiles.types.max_results
    import capo_route53profiles.types.next_token
    import capo_route53profiles.types.resource_id


class ListProfileAssociationsRequest(TypedDict, closed=True):
    resource_id: NotRequired["capo_route53profiles.types.resource_id.ResourceId"]
    """<p> ID of the VPC. </p>"""
    profile_id: NotRequired["capo_route53profiles.types.resource_id.ResourceId"]
    """<p> ID of the Profile. </p>"""
    max_results: NotRequired["capo_route53profiles.types.max_results.MaxResults"]
    """<p> The maximum number of objects that you want to return for this request. If more objects are available, in the response, a <code>NextToken</code> value, which you can use in a subsequent call to get the next batch of objects, is provided.</p> <p> If you don't specify a value for <code>MaxResults</code>, up to 100 objects are returned. </p>"""
    next_token: NotRequired["capo_route53profiles.types.next_token.NextToken"]
    """<p> For the first call to this list request, omit this value. </p> <p>When you request a list of objects, at most the number of objects specified by <code>MaxResults</code> is returned. If more objects are available for retrieval, a <code>NextToken</code> value is returned in the response. To retrieve the next batch of objects, use the token that was returned for the prior request in your next request.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListProfileAssociationsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListProfileAssociationsRequest:
    out: ListProfileAssociationsRequest = {}  # type: ignore[typeddict-item]
    if data.get("ResourceId") is not None:
        out["resource_id"] = data["ResourceId"]
    if data.get("ProfileId") is not None:
        out["profile_id"] = data["ProfileId"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
