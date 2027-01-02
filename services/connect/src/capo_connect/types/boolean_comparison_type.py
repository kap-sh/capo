"""Generated from Smithy shape ``com.amazonaws.connect#BooleanComparisonType``."""

from typing import Literal, TypeAlias

BooleanComparisonType: TypeAlias = Literal[
    "IS_TRUE",
    "IS_FALSE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: BooleanComparisonType) -> str:
    return value
