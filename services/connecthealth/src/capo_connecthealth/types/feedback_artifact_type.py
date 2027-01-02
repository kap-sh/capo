"""Generated from Smithy shape ``com.amazonaws.connecthealth#FeedbackArtifactType``."""

from typing import Literal, TypeAlias

FeedbackArtifactType: TypeAlias = Literal[
    "CLINICAL_DOC",
    "MEDICAL_CODES",
]


# --- restJson1 ser/de ---
def _serialize_json(value: FeedbackArtifactType) -> str:
    return value
