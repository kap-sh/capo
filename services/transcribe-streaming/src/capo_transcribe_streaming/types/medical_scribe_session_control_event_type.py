"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#MedicalScribeSessionControlEventType``."""

from typing import Literal, TypeAlias

MedicalScribeSessionControlEventType: TypeAlias = Literal["END_OF_SESSION",]


# --- restJson1 ser/de ---
def _serialize_json(value: MedicalScribeSessionControlEventType) -> str:
    return value
