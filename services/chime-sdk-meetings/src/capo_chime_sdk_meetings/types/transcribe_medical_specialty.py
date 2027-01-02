"""Generated from Smithy shape ``com.amazonaws.chimesdkmeetings#TranscribeMedicalSpecialty``."""

from typing import Literal, TypeAlias

TranscribeMedicalSpecialty: TypeAlias = Literal[
    "PRIMARYCARE",
    "CARDIOLOGY",
    "NEUROLOGY",
    "ONCOLOGY",
    "RADIOLOGY",
    "UROLOGY",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TranscribeMedicalSpecialty) -> str:
    return value
