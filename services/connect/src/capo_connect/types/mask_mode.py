"""Generated from Smithy shape ``com.amazonaws.connect#MaskMode``."""

from typing import Literal, TypeAlias

MaskMode: TypeAlias = Literal[
    "PII",
    "EntityType",
]


# --- restJson1 ser/de ---
def _serialize_json(value: MaskMode) -> str:
    return value
