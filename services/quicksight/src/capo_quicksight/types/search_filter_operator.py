"""Generated from Smithy shape ``com.amazonaws.quicksight#SearchFilterOperator``."""

from typing import Literal, TypeAlias

SearchFilterOperator: TypeAlias = Literal[
    "StringEquals",
    "StringLike",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SearchFilterOperator) -> str:
    return value
