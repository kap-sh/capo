"""Generated from Smithy shape ``com.amazonaws.connect#AgentIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.agent_id

AgentIds: TypeAlias = list["capo_connect.types.agent_id.AgentId"]


# --- restJson1 ser/de ---
def _serialize_json(value: AgentIds) -> list:
    return list(value)


def _deserialize_json(data: list) -> AgentIds:
    return [item for item in data if item is not None]
