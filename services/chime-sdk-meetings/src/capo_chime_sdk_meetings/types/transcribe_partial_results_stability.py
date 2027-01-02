"""Generated from Smithy shape ``com.amazonaws.chimesdkmeetings#TranscribePartialResultsStability``."""

from typing import Literal, TypeAlias

TranscribePartialResultsStability: TypeAlias = Literal[
    "low",
    "medium",
    "high",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TranscribePartialResultsStability) -> str:
    return value
