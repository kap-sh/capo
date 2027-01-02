"""Generated from Smithy shape ``com.amazonaws.mediatailor#Tier``."""

from typing import Literal, TypeAlias

Tier: TypeAlias = Literal[
    "BASIC",
    "STANDARD",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Tier) -> str:
    return value
