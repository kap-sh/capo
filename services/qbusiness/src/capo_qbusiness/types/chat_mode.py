"""Generated from Smithy shape ``com.amazonaws.qbusiness#ChatMode``."""

from typing import Literal, TypeAlias

ChatMode: TypeAlias = Literal[
    "RETRIEVAL_MODE",
    "CREATOR_MODE",
    "PLUGIN_MODE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ChatMode) -> str:
    return value
