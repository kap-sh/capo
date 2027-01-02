"""Generated from Smithy shape ``com.amazonaws.connect#InitiateAs``."""

from typing import Literal, TypeAlias

InitiateAs: TypeAlias = Literal[
    "CONNECTED_TO_USER",
    "COMPLETED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: InitiateAs) -> str:
    return value
