"""Generated from Smithy shape ``com.amazonaws.groundstation#GetAgentConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_groundstation.types.uuid


class GetAgentConfigurationResponse(TypedDict, closed=True):
    agent_id: NotRequired["capo_groundstation.types.uuid.Uuid"]
    """<p>UUID of agent.</p>"""
    tasking_document: NotRequired["str"]
    """<p>Tasking document for agent.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetAgentConfigurationResponse:
    out: GetAgentConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("agentId") is not None:
        out["agent_id"] = data["agentId"]
    if data.get("taskingDocument") is not None:
        out["tasking_document"] = data["taskingDocument"]
    return out
