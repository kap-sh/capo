"""Generated from Smithy shape ``com.amazonaws.quicksight#FilterOperator``."""

from typing import Literal, TypeAlias

FilterOperator: TypeAlias = Literal[
    "StringEquals",
    "StringLike",
]


# --- restJson1 ser/de ---
def _serialize_json(value: FilterOperator) -> str:
    return value
