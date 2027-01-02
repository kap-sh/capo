"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#MedicalScribeTranscriptItemType``."""

from typing import Literal, TypeAlias, cast

MedicalScribeTranscriptItemType: TypeAlias = Literal[
    "pronunciation",
    "punctuation",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> MedicalScribeTranscriptItemType:
    return cast(MedicalScribeTranscriptItemType, data)
