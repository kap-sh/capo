"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#SlotTypeFilterName``."""

from typing import Literal, TypeAlias

SlotTypeFilterName: TypeAlias = Literal[
    "SlotTypeName",
    "ExternalSourceType",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SlotTypeFilterName) -> str:
    return value
