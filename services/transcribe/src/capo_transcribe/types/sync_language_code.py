"""Generated from Smithy shape ``com.amazonaws.transcribe#SyncLanguageCode``."""

from typing import Literal, TypeAlias, cast

SyncLanguageCode: TypeAlias = Literal[
    "en-US",
    "en-AB",
    "en-AU",
    "en-GB",
    "en-IE",
    "en-IN",
    "en-WL",
    "en-ZA",
    "en-NZ",
    "es-US",
    "es-ES",
    "es-MX",
    "fr-FR",
    "fr-CA",
    "it-IT",
    "de-DE",
    "de-CH",
    "ja-JP",
    "pt-BR",
    "pt-PT",
    "zh-CN",
    "zh-TW",
    "zh-HK",
    "ko-KR",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SyncLanguageCode) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> SyncLanguageCode:
    return cast(SyncLanguageCode, data)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SyncLanguageCode) -> str:
    return value


def deserialize_cbor(data: str) -> SyncLanguageCode:
    return cast(SyncLanguageCode, data)
