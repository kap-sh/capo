"""Generated from Smithy shape ``com.amazonaws.ssmsap#FilterOperator``."""

from typing import Literal, TypeAlias

FilterOperator: TypeAlias = Literal[
    "Equals",
    "GreaterThanOrEquals",
    "LessThanOrEquals",
]


# --- restJson1 ser/de ---
def _serialize_json(value: FilterOperator) -> str:
    return value
