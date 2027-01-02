"""Generated from Smithy shape ``com.amazonaws.bedrockagent#GetAgentAliasResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_bedrock_agent.errors import DeserializationError

if TYPE_CHECKING:
    import capo_bedrock_agent.types.agent_alias


class GetAgentAliasResponse(TypedDict, closed=True):
    agent_alias: "capo_bedrock_agent.types.agent_alias.AgentAlias"
    """<p>Contains information about the alias.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetAgentAliasResponse:
    out: GetAgentAliasResponse = {}  # type: ignore[typeddict-item]
    if data.get("agentAlias") is not None:
        import capo_bedrock_agent.types.agent_alias

        out["agent_alias"] = capo_bedrock_agent.types.agent_alias._deserialize_json(
            data["agentAlias"]
        )
    else:
        raise DeserializationError("GetAgentAliasResponse.agent_alias required")
    return out
