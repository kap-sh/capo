"""Generated from Smithy shape ``com.amazonaws.quicksight#SortOrder``."""

from typing import Literal, TypeAlias

SortOrder: TypeAlias = Literal[
    "ASC",
    "DESC",
]


# --- restJson1 ser/de ---
def serialize_json(value: SortOrder) -> str:
    return value
