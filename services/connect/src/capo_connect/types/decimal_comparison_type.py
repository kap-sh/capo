"""Generated from Smithy shape ``com.amazonaws.connect#DecimalComparisonType``."""

from typing import Literal, TypeAlias

DecimalComparisonType: TypeAlias = Literal[
    "GREATER_OR_EQUAL",
    "GREATER",
    "LESSER_OR_EQUAL",
    "LESSER",
    "EQUAL",
    "NOT_EQUAL",
    "RANGE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DecimalComparisonType) -> str:
    return value
