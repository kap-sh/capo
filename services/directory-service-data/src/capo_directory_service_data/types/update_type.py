"""Generated from Smithy shape ``com.amazonaws.directoryservicedata#UpdateType``."""

from typing import Literal, TypeAlias

UpdateType: TypeAlias = Literal[
    "ADD",
    "REPLACE",
    "REMOVE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateType) -> str:
    return value
