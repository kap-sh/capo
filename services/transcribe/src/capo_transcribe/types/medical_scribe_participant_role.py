"""Generated from Smithy shape ``com.amazonaws.transcribe#MedicalScribeParticipantRole``."""

from typing import Literal, TypeAlias, cast

MedicalScribeParticipantRole: TypeAlias = Literal[
    "PATIENT",
    "CLINICIAN",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MedicalScribeParticipantRole) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> MedicalScribeParticipantRole:
    return cast(MedicalScribeParticipantRole, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: MedicalScribeParticipantRole) -> str:
    return value


def _deserialize_cbor(data: str) -> MedicalScribeParticipantRole:
    return cast(MedicalScribeParticipantRole, data)
