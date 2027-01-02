"""Generated from Smithy shape ``com.amazonaws.lexruntimev2#ConversationMode``."""

from typing import Literal, TypeAlias

ConversationMode: TypeAlias = Literal[
    "AUDIO",
    "TEXT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ConversationMode) -> str:
    return value
