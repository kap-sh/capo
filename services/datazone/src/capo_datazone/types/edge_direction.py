"""Generated from Smithy shape ``com.amazonaws.datazone#EdgeDirection``."""

from typing import Literal, TypeAlias

EdgeDirection: TypeAlias = Literal[
    "UPSTREAM",
    "DOWNSTREAM",
]


# --- restJson1 ser/de ---
def _serialize_json(value: EdgeDirection) -> str:
    return value
