"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#SortOrder``."""

from typing import Literal, TypeAlias

SortOrder: TypeAlias = Literal[
    "Ascending",
    "Descending",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SortOrder) -> str:
    return value
