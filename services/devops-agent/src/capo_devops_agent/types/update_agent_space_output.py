"""Generated from Smithy shape ``com.amazonaws.devopsagent#UpdateAgentSpaceOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_devops_agent.errors import DeserializationError

if TYPE_CHECKING:
    import capo_devops_agent.types.agent_space


class UpdateAgentSpaceOutput(TypedDict, closed=True):
    agent_space: "capo_devops_agent.types.agent_space.AgentSpace"


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateAgentSpaceOutput:
    out: UpdateAgentSpaceOutput = {}  # type: ignore[typeddict-item]
    if data.get("agentSpace") is not None:
        import capo_devops_agent.types.agent_space

        out["agent_space"] = capo_devops_agent.types.agent_space._deserialize_json(
            data["agentSpace"]
        )
    else:
        raise DeserializationError("UpdateAgentSpaceOutput.agent_space required")
    return out


def _redact_sensitive(value: UpdateAgentSpaceOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "agent_space" in value:
        import capo_devops_agent.types.agent_space

        out["agent_space"] = capo_devops_agent.types.agent_space._redact_sensitive(
            value["agent_space"]
        )
    return out
