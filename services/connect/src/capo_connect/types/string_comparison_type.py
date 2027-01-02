"""Generated from Smithy shape ``com.amazonaws.connect#StringComparisonType``."""

from typing import Literal, TypeAlias

StringComparisonType: TypeAlias = Literal[
    "STARTS_WITH",
    "CONTAINS",
    "EXACT",
    "RELEVANCE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: StringComparisonType) -> str:
    return value
