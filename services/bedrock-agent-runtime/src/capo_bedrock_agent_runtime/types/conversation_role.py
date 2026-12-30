"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#ConversationRole``."""

from typing import Literal, TypeAlias

ConversationRole: TypeAlias = Literal[
    "user",
    "assistant",
]


# --- restJson1 ser/de ---
def serialize_json(value: ConversationRole) -> str:
    return value
