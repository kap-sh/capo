"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#MedicalScribeParticipantRole``."""

from typing import Literal, TypeAlias, cast

MedicalScribeParticipantRole: TypeAlias = Literal[
    "PATIENT",
    "CLINICIAN",
]


# --- restJson1 ser/de ---
def _serialize_json(value: MedicalScribeParticipantRole) -> str:
    return value


def _deserialize_json(data: str) -> MedicalScribeParticipantRole:
    return cast(MedicalScribeParticipantRole, data)
