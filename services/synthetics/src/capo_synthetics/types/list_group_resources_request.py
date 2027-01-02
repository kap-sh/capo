"""Generated from Smithy shape ``com.amazonaws.synthetics#ListGroupResourcesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_synthetics.types.group_identifier
    import capo_synthetics.types.max_group_results
    import capo_synthetics.types.pagination_token


class ListGroupResourcesRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_synthetics.types.pagination_token.PaginationToken"]
    """<p>A token that indicates that there is more data available. You can use this token in a subsequent operation to retrieve the next set of results.</p>"""
    max_results: NotRequired["capo_synthetics.types.max_group_results.MaxGroupResults"]
    """<p>Specify this parameter to limit how many canary ARNs are returned each time you use the <code>ListGroupResources</code> operation. If you omit this parameter, the default of 20 is used.</p>"""
    group_identifier: "capo_synthetics.types.group_identifier.GroupIdentifier"
    """<p>Specifies the group to return information for. You can specify the group name, the ARN, or the group ID as the <code>GroupIdentifier</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListGroupResourcesRequest) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out
