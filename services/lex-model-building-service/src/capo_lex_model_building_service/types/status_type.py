"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#StatusType``."""

from typing import Literal, TypeAlias

StatusType: TypeAlias = Literal[
    "Detected",
    "Missed",
]


# --- restJson1 ser/de ---
def _serialize_json(value: StatusType) -> str:
    return value
