"""Generated from Smithy shape ``com.amazonaws.deadline#CompletedStatus``."""

from typing import Literal, TypeAlias

CompletedStatus: TypeAlias = Literal[
    "SUCCEEDED",
    "FAILED",
    "INTERRUPTED",
    "CANCELED",
    "NEVER_ATTEMPTED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: CompletedStatus) -> str:
    return value
