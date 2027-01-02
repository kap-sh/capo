"""Generated from Smithy shape ``com.amazonaws.cognitosync#Operation``."""

from typing import Literal, TypeAlias

Operation: TypeAlias = Literal[
    "replace",
    "remove",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Operation) -> str:
    return value
