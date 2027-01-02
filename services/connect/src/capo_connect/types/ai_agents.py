"""Generated from Smithy shape ``com.amazonaws.connect#AiAgents``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.ai_agent_info

AiAgents: TypeAlias = list["capo_connect.types.ai_agent_info.AiAgentInfo"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AiAgents:
    import capo_connect.types.ai_agent_info

    out: AiAgents = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.ai_agent_info._deserialize_json(item))
    return out
