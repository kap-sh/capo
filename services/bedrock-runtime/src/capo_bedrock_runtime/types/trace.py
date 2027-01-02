"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#Trace``."""

from typing import Literal, TypeAlias

Trace: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
    "ENABLED_FULL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Trace) -> str:
    return value
