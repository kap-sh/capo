"""Generated from Smithy shape ``com.amazonaws.transcribe#VocabularyState``."""

from typing import Literal, TypeAlias, cast

VocabularyState: TypeAlias = Literal[
    "PENDING",
    "READY",
    "FAILED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: VocabularyState) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> VocabularyState:
    return cast(VocabularyState, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: VocabularyState) -> str:
    return value


def _deserialize_cbor(data: str) -> VocabularyState:
    return cast(VocabularyState, data)
