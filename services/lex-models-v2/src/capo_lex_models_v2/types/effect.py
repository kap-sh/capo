"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#Effect``."""

from typing import Literal, TypeAlias

Effect: TypeAlias = Literal[
    "Allow",
    "Deny",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Effect) -> str:
    return value
