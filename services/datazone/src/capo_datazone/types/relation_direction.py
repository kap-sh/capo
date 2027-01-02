"""Generated from Smithy shape ``com.amazonaws.datazone#RelationDirection``."""

from typing import Literal, TypeAlias

RelationDirection: TypeAlias = Literal[
    "IN",
    "OUT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RelationDirection) -> str:
    return value
