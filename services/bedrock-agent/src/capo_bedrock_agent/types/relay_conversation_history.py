"""Generated from Smithy shape ``com.amazonaws.bedrockagent#RelayConversationHistory``."""

from typing import Literal, TypeAlias, cast

RelayConversationHistory: TypeAlias = Literal[
    "TO_COLLABORATOR",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RelayConversationHistory) -> str:
    return value


def _deserialize_json(data: str) -> RelayConversationHistory:
    return cast(RelayConversationHistory, data)
