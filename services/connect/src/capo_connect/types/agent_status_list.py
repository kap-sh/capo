"""Generated from Smithy shape ``com.amazonaws.connect#AgentStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.agent_status

AgentStatusList: TypeAlias = list["capo_connect.types.agent_status.AgentStatus"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AgentStatusList:
    import capo_connect.types.agent_status

    out: AgentStatusList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.agent_status._deserialize_json(item))
    return out
