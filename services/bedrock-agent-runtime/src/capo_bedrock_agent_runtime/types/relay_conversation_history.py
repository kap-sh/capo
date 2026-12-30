"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#RelayConversationHistory``."""

from typing import Literal, TypeAlias

RelayConversationHistory: TypeAlias = Literal[
    "TO_COLLABORATOR",
    "DISABLED",
]


# --- restJson1 ser/de ---
def serialize_json(value: RelayConversationHistory) -> str:
    return value
