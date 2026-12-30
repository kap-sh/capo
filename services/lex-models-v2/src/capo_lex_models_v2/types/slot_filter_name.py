"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#SlotFilterName``."""

from typing import Literal, TypeAlias

SlotFilterName: TypeAlias = Literal["SlotName",]


# --- restJson1 ser/de ---
def serialize_json(value: SlotFilterName) -> str:
    return value
