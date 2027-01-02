"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#AllowedResponseHeaders``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.http_header_name

AllowedResponseHeaders: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.http_header_name.HttpHeaderName"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AllowedResponseHeaders) -> list:
    return list(value)


def _deserialize_json(data: list) -> AllowedResponseHeaders:
    return [item for item in data if item is not None]
