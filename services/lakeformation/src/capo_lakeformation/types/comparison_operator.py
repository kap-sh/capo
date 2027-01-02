"""Generated from Smithy shape ``com.amazonaws.lakeformation#ComparisonOperator``."""

from typing import Literal, TypeAlias

ComparisonOperator: TypeAlias = Literal[
    "EQ",
    "NE",
    "LE",
    "LT",
    "GE",
    "GT",
    "CONTAINS",
    "NOT_CONTAINS",
    "BEGINS_WITH",
    "IN",
    "BETWEEN",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ComparisonOperator) -> str:
    return value
