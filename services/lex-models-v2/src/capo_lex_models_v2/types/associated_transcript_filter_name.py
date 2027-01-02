"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AssociatedTranscriptFilterName``."""

from typing import Literal, TypeAlias

AssociatedTranscriptFilterName: TypeAlias = Literal[
    "IntentId",
    "SlotTypeId",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AssociatedTranscriptFilterName) -> str:
    return value
