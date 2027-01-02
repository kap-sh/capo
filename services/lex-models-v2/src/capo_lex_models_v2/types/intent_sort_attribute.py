"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#IntentSortAttribute``."""

from typing import Literal, TypeAlias

IntentSortAttribute: TypeAlias = Literal[
    "IntentName",
    "LastUpdatedDateTime",
]


# --- restJson1 ser/de ---
def _serialize_json(value: IntentSortAttribute) -> str:
    return value
