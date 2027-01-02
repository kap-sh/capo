"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#SlotTypeFilterOperator``."""

from typing import Literal, TypeAlias

SlotTypeFilterOperator: TypeAlias = Literal[
    "CO",
    "EQ",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SlotTypeFilterOperator) -> str:
    return value
