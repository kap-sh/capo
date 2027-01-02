"""Generated from Smithy shape ``com.amazonaws.datazone#FilterOperator``."""

from typing import Literal, TypeAlias

FilterOperator: TypeAlias = Literal[
    "EQ",
    "LE",
    "LT",
    "GE",
    "GT",
    "TEXT_SEARCH",
]


# --- restJson1 ser/de ---
def _serialize_json(value: FilterOperator) -> str:
    return value
