"""Generated from Smithy shape ``com.amazonaws.chimesdkmeetings#TranscribeMedicalType``."""

from typing import Literal, TypeAlias

TranscribeMedicalType: TypeAlias = Literal[
    "CONVERSATION",
    "DICTATION",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TranscribeMedicalType) -> str:
    return value
