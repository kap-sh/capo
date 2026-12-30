"""Generated from Smithy shape ``com.amazonaws.connect#SortOrder``."""

from typing import Literal, TypeAlias

SortOrder: TypeAlias = Literal[
    "ASCENDING",
    "DESCENDING",
]


# --- restJson1 ser/de ---
def serialize_json(value: SortOrder) -> str:
    return value
