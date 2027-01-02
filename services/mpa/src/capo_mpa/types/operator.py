"""Generated from Smithy shape ``com.amazonaws.mpa#Operator``."""

from typing import Literal, TypeAlias

Operator: TypeAlias = Literal[
    "EQ",
    "NE",
    "GT",
    "LT",
    "GTE",
    "LTE",
    "CONTAINS",
    "NOT_CONTAINS",
    "BETWEEN",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Operator) -> str:
    return value
