"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#SlotSortAttribute``."""

from typing import Literal, TypeAlias

SlotSortAttribute: TypeAlias = Literal[
    "SlotName",
    "LastUpdatedDateTime",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SlotSortAttribute) -> str:
    return value
