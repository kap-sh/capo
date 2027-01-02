"""Generated from Smithy shape ``com.amazonaws.connect#Behavior``."""

from typing import Literal, TypeAlias

Behavior: TypeAlias = Literal[
    "Enable",
    "Disable",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Behavior) -> str:
    return value
