"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#SearchOrder``."""

from typing import Literal, TypeAlias

SearchOrder: TypeAlias = Literal[
    "Ascending",
    "Descending",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SearchOrder) -> str:
    return value
