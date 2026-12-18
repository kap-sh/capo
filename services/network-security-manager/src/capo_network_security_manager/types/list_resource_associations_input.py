"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#ListResourceAssociationsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_network_security_manager.types.max_results
    import capo_network_security_manager.types.next_token
    import capo_network_security_manager.types.resource_identifier


class ListResourceAssociationsInput(TypedDict, closed=True):
    resource_identifier: (
        "capo_network_security_manager.types.resource_identifier.ResourceIdentifier"
    )
    """<p>The identifier of the resource to list associations for. This is the resource's Amazon Resource Name (ARN).</p>"""
    max_results: NotRequired[
        "capo_network_security_manager.types.max_results.MaxResults"
    ]
    """<p>The maximum number of results to return in a single call. Valid range: 1-100. To retrieve the remaining results, use the returned <code>nextToken</code> value in a subsequent call.</p>"""
    next_token: NotRequired["capo_network_security_manager.types.next_token.NextToken"]
    """<p>The token for the next page of results. To retrieve the next page, call the operation again and provide this value. When there are no more results, this value is null.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListResourceAssociationsInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListResourceAssociationsInput:
    out: ListResourceAssociationsInput = {}  # type: ignore[typeddict-item]
    if data.get("resourceIdentifier") is not None:
        out["resource_identifier"] = data["resourceIdentifier"]
    else:
        out["resource_identifier"] = ""
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
