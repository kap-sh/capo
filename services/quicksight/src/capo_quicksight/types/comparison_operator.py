"""Generated from Smithy shape ``com.amazonaws.quicksight#ComparisonOperator``."""

from typing import Literal, TypeAlias

ComparisonOperator: TypeAlias = Literal[
    "StringEquals",
    "StringLike",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ComparisonOperator) -> str:
    return value
