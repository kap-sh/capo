"""Generated from Smithy shape ``com.amazonaws.transcribe#LanguageDetectionMode``."""

from typing import Literal, TypeAlias, cast

LanguageDetectionMode: TypeAlias = Literal["IDENTIFY_LANGUAGE",]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: LanguageDetectionMode) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> LanguageDetectionMode:
    return cast(LanguageDetectionMode, data)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: LanguageDetectionMode) -> str:
    return value


def deserialize_cbor(data: str) -> LanguageDetectionMode:
    return cast(LanguageDetectionMode, data)
