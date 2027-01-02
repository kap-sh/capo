"""Generated from Smithy shape ``com.amazonaws.transcribe#RedactionType``."""

from typing import Literal, TypeAlias, cast

RedactionType: TypeAlias = Literal["PII",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RedactionType) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> RedactionType:
    return cast(RedactionType, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RedactionType) -> str:
    return value


def _deserialize_cbor(data: str) -> RedactionType:
    return cast(RedactionType, data)
