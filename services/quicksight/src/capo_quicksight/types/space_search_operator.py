"""Generated from Smithy shape ``com.amazonaws.quicksight#SpaceSearchOperator``."""

from typing import Literal, TypeAlias

SpaceSearchOperator: TypeAlias = Literal[
    "STRING_EQUALS",
    "STRING_LIKE",
    "NUMBER_RANGE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SpaceSearchOperator) -> str:
    return value
