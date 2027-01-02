"""Generated from Smithy shape ``com.amazonaws.bedrockagent#AssociateAgentCollaboratorResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_bedrock_agent.errors import DeserializationError

if TYPE_CHECKING:
    import capo_bedrock_agent.types.agent_collaborator


class AssociateAgentCollaboratorResponse(TypedDict, closed=True):
    agent_collaborator: "capo_bedrock_agent.types.agent_collaborator.AgentCollaborator"
    """<p>Details about the collaborator.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssociateAgentCollaboratorResponse:
    out: AssociateAgentCollaboratorResponse = {}  # type: ignore[typeddict-item]
    if data.get("agentCollaborator") is not None:
        import capo_bedrock_agent.types.agent_collaborator

        out["agent_collaborator"] = (
            capo_bedrock_agent.types.agent_collaborator._deserialize_json(
                data["agentCollaborator"]
            )
        )
    else:
        raise DeserializationError(
            "AssociateAgentCollaboratorResponse.agent_collaborator required"
        )
    return out


def _redact_sensitive(value: AssociateAgentCollaboratorResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "agent_collaborator" in value:
        import capo_bedrock_agent.types.agent_collaborator

        out["agent_collaborator"] = (
            capo_bedrock_agent.types.agent_collaborator._redact_sensitive(
                value["agent_collaborator"]
            )
        )
    return out
