"""Generated from Smithy shape ``com.amazonaws.connectcontactlens#TagComparisonType``."""

from typing import Literal, TypeAlias

TagComparisonType: TypeAlias = Literal[
    "EQUALS",
    "NOT_EQUALS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TagComparisonType) -> str:
    return value
