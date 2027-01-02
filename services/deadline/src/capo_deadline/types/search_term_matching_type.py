"""Generated from Smithy shape ``com.amazonaws.deadline#SearchTermMatchingType``."""

from typing import Literal, TypeAlias

SearchTermMatchingType: TypeAlias = Literal[
    "FUZZY_MATCH",
    "CONTAINS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SearchTermMatchingType) -> str:
    return value
