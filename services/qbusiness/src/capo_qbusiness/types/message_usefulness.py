"""Generated from Smithy shape ``com.amazonaws.qbusiness#MessageUsefulness``."""

from typing import Literal, TypeAlias

MessageUsefulness: TypeAlias = Literal[
    "USEFUL",
    "NOT_USEFUL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: MessageUsefulness) -> str:
    return value
