"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#ListPublishersRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.max_results
    import capo_agent_registry_control.types.next_token


class ListPublishersRequest(TypedDict, closed=True):
    max_results: NotRequired["capo_agent_registry_control.types.max_results.MaxResults"]
    """<p>The maximum number of results to return in a single call.</p>"""
    next_token: NotRequired["capo_agent_registry_control.types.next_token.NextToken"]
    """<p>The token for the next page of results. Use the value returned in the previous response.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListPublishersRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListPublishersRequest:
    out: ListPublishersRequest = {}  # type: ignore[typeddict-item]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
