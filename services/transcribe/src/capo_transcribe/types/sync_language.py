"""Generated from Smithy shape ``com.amazonaws.transcribe#SyncLanguage``."""

from typing import Literal, TypeAlias

SyncLanguage: TypeAlias = Literal[
    "en",
    "es",
    "fr",
    "it",
    "de",
    "ja",
    "pt",
    "ko",
    "zh-CN",
    "zh-TW",
    "zh-HK",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SyncLanguage) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SyncLanguage) -> str:
    return value
