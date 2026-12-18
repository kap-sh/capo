"""Generated from Smithy shape ``com.amazonaws.synthetics#ListAssociatedGroupsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_synthetics.types.canary_arn
    import capo_synthetics.types.max_group_results
    import capo_synthetics.types.pagination_token


class ListAssociatedGroupsRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_synthetics.types.pagination_token.PaginationToken"]
    """<p>A token that indicates that there is more data available. You can use this token in a subsequent operation to retrieve the next set of results.</p>"""
    max_results: NotRequired["capo_synthetics.types.max_group_results.MaxGroupResults"]
    """<p>Specify this parameter to limit how many groups are returned each time you use the <code>ListAssociatedGroups</code> operation. If you omit this parameter, the default of 20 is used.</p>"""
    resource_arn: "capo_synthetics.types.canary_arn.CanaryArn"
    """<p>The ARN of the canary that you want to view groups for.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListAssociatedGroupsRequest) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out


def deserialize_json(data: dict) -> ListAssociatedGroupsRequest:
    out: ListAssociatedGroupsRequest = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    else:
        out["resource_arn"] = ""
    return out
