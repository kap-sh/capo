"""Generated from Smithy shape ``com.amazonaws.bedrockagent#DeleteAgentAliasRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent.types.agent_alias_id
    import capo_bedrock_agent.types.id


class DeleteAgentAliasRequest(TypedDict, closed=True):
    agent_id: "capo_bedrock_agent.types.id.Id"
    """<p>The unique identifier of the agent that the alias belongs to.</p>"""
    agent_alias_id: "capo_bedrock_agent.types.agent_alias_id.AgentAliasId"
    """<p>The unique identifier of the alias to delete.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteAgentAliasRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteAgentAliasRequest:
    out: DeleteAgentAliasRequest = {}  # type: ignore[typeddict-item]
    if data.get("agentId") is not None:
        out["agent_id"] = data["agentId"]
    else:
        out["agent_id"] = ""
    if data.get("agentAliasId") is not None:
        out["agent_alias_id"] = data["agentAliasId"]
    else:
        out["agent_alias_id"] = ""
    return out
