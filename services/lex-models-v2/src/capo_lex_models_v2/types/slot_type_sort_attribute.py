"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#SlotTypeSortAttribute``."""

from typing import Literal, TypeAlias

SlotTypeSortAttribute: TypeAlias = Literal[
    "SlotTypeName",
    "LastUpdatedDateTime",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SlotTypeSortAttribute) -> str:
    return value
