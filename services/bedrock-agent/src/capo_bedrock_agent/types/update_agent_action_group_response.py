"""Generated from Smithy shape ``com.amazonaws.bedrockagent#UpdateAgentActionGroupResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_bedrock_agent.errors import DeserializationError

if TYPE_CHECKING:
    import capo_bedrock_agent.types.agent_action_group


class UpdateAgentActionGroupResponse(TypedDict, closed=True):
    agent_action_group: "capo_bedrock_agent.types.agent_action_group.AgentActionGroup"
    """<p>Contains details about the action group that was updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateAgentActionGroupResponse:
    out: UpdateAgentActionGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("agentActionGroup") is not None:
        import capo_bedrock_agent.types.agent_action_group

        out["agent_action_group"] = (
            capo_bedrock_agent.types.agent_action_group._deserialize_json(
                data["agentActionGroup"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateAgentActionGroupResponse.agent_action_group required"
        )
    return out


def _redact_sensitive(value: UpdateAgentActionGroupResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "agent_action_group" in value:
        import capo_bedrock_agent.types.agent_action_group

        out["agent_action_group"] = (
            capo_bedrock_agent.types.agent_action_group._redact_sensitive(
                value["agent_action_group"]
            )
        )
    return out
