"""Generated from Smithy shape ``com.amazonaws.devopsagent#AgentSpaceList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_devops_agent.types.agent_space

AgentSpaceList: TypeAlias = list["capo_devops_agent.types.agent_space.AgentSpace"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AgentSpaceList:
    import capo_devops_agent.types.agent_space

    out: AgentSpaceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_devops_agent.types.agent_space._deserialize_json(item))
    return out


def _redact_sensitive(value: AgentSpaceList) -> list[Any]:
    import capo_devops_agent.types.agent_space

    return [
        capo_devops_agent.types.agent_space._redact_sensitive(item) for item in value
    ]
