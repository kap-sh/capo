"""Generated from Smithy shape ``com.amazonaws.devopsagent#MCPToolsList``."""

from typing import TypeAlias

MCPToolsList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: MCPToolsList) -> list:
    return list(value)


def _deserialize_json(data: list) -> MCPToolsList:
    return [item for item in data if item is not None]
