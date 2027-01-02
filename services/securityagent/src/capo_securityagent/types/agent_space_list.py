"""Generated from Smithy shape ``com.amazonaws.securityagent#AgentSpaceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.agent_space

AgentSpaceList: TypeAlias = list["capo_securityagent.types.agent_space.AgentSpace"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AgentSpaceList:
    import capo_securityagent.types.agent_space

    out: AgentSpaceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityagent.types.agent_space._deserialize_json(item))
    return out
