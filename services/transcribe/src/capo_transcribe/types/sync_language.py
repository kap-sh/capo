"""Generated from Smithy shape ``com.amazonaws.transcribe#SyncLanguage``."""

from typing import Literal, TypeAlias, cast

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
def serialize_aws_json_1_1(value: SyncLanguage) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> SyncLanguage:
    return cast(SyncLanguage, data)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SyncLanguage) -> str:
    return value


def deserialize_cbor(data: str) -> SyncLanguage:
    return cast(SyncLanguage, data)
