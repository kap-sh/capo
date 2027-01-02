"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#AllowedClientsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.allowed_client

AllowedClientsList: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.allowed_client.AllowedClient"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AllowedClientsList) -> list:
    return list(value)


def _deserialize_json(data: list) -> AllowedClientsList:
    return [item for item in data if item is not None]
