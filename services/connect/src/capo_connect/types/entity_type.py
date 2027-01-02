"""Generated from Smithy shape ``com.amazonaws.connect#EntityType``."""

from typing import Literal, TypeAlias

EntityType: TypeAlias = Literal[
    "USER",
    "AI_AGENT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: EntityType) -> str:
    return value
