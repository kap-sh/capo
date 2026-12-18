"""Generated from Smithy shape ``com.amazonaws.devopsagent#GetAssociationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_devops_agent.types.agent_space_id
    import capo_devops_agent.types.association_id


class GetAssociationInput(TypedDict, closed=True):
    agent_space_id: "capo_devops_agent.types.agent_space_id.AgentSpaceId"
    """<p>The unique identifier of the AgentSpace</p>"""
    association_id: "capo_devops_agent.types.association_id.AssociationId"
    """<p>The unique identifier of the given association.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetAssociationInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetAssociationInput:
    out: GetAssociationInput = {}  # type: ignore[typeddict-item]
    if data.get("agentSpaceId") is not None:
        out["agent_space_id"] = data["agentSpaceId"]
    else:
        out["agent_space_id"] = ""
    if data.get("associationId") is not None:
        out["association_id"] = data["associationId"]
    else:
        out["association_id"] = ""
    return out
