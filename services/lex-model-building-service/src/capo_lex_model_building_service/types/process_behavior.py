"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#ProcessBehavior``."""

from typing import Literal, TypeAlias

ProcessBehavior: TypeAlias = Literal[
    "SAVE",
    "BUILD",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ProcessBehavior) -> str:
    return value
