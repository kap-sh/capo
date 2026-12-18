"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#ListPublisherAssociationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.max_results
    import capo_agent_registry_control.types.next_token
    import capo_agent_registry_control.types.publisher_identifier_arn


class ListPublisherAssociationsRequest(TypedDict, closed=True):
    publisher_arn: NotRequired[
        "capo_agent_registry_control.types.publisher_identifier_arn.PublisherIdentifierArn"
    ]
    """<p>The Amazon Resource Name (ARN) of a publisher. If you specify it, only the associations for this publisher are returned.</p>"""
    max_results: NotRequired["capo_agent_registry_control.types.max_results.MaxResults"]
    """<p>The maximum number of results to return in a single call.</p>"""
    next_token: NotRequired["capo_agent_registry_control.types.next_token.NextToken"]
    """<p>The token for the next page of results. Use the value returned in the previous response.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListPublisherAssociationsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListPublisherAssociationsRequest:
    out: ListPublisherAssociationsRequest = {}  # type: ignore[typeddict-item]
    if data.get("publisherArn") is not None:
        out["publisher_arn"] = data["publisherArn"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
