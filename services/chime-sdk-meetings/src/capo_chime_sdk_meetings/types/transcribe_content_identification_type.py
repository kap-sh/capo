"""Generated from Smithy shape ``com.amazonaws.chimesdkmeetings#TranscribeContentIdentificationType``."""

from typing import Literal, TypeAlias

TranscribeContentIdentificationType: TypeAlias = Literal["PII",]


# --- restJson1 ser/de ---
def _serialize_json(value: TranscribeContentIdentificationType) -> str:
    return value
