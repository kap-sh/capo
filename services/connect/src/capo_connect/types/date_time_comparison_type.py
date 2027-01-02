"""Generated from Smithy shape ``com.amazonaws.connect#DateTimeComparisonType``."""

from typing import Literal, TypeAlias

DateTimeComparisonType: TypeAlias = Literal[
    "GREATER_THAN",
    "LESS_THAN",
    "GREATER_THAN_OR_EQUAL_TO",
    "LESS_THAN_OR_EQUAL_TO",
    "EQUAL_TO",
    "RANGE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DateTimeComparisonType) -> str:
    return value
