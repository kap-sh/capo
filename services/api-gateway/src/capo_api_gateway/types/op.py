"""Generated from Smithy shape ``com.amazonaws.apigateway#Op``."""

from typing import Literal, TypeAlias

Op: TypeAlias = Literal[
    "add",
    "remove",
    "replace",
    "move",
    "copy",
    "test",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Op) -> str:
    return value
