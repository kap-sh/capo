"""Generated from Smithy shape ``com.amazonaws.transcribe#LanguageDetectionMode``."""

from typing import Literal, TypeAlias

LanguageDetectionMode: TypeAlias = Literal["IDENTIFY_LANGUAGE",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LanguageDetectionMode) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: LanguageDetectionMode) -> str:
    return value
