"""Generated from Smithy shape ``com.amazonaws.devopsagent#ListAssociationsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_agent.types.agent_space_id
    import capo_devops_agent.types.next_token


class ListAssociationsInput(TypedDict, closed=True):
    agent_space_id: "capo_devops_agent.types.agent_space_id.AgentSpaceId"
    """<p>The unique identifier of the AgentSpace</p>"""
    max_results: NotRequired["int"]
    """<p>Maximum number of results to return in a single call.</p>"""
    next_token: NotRequired["capo_devops_agent.types.next_token.NextToken"]
    """<p>Token for the next page of results.</p>"""
    filter_service_types: NotRequired["str"]
    """<p>A comma-separated list of service types to filter list associations output</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListAssociationsInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListAssociationsInput:
    out: ListAssociationsInput = {}  # type: ignore[typeddict-item]
    if data.get("agentSpaceId") is not None:
        out["agent_space_id"] = data["agentSpaceId"]
    else:
        out["agent_space_id"] = ""
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("filterServiceTypes") is not None:
        out["filter_service_types"] = data["filterServiceTypes"]
    return out
