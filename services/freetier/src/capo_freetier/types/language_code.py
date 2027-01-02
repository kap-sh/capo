"""Generated from Smithy shape ``com.amazonaws.freetier#LanguageCode``."""

from typing import Literal, TypeAlias

LanguageCode: TypeAlias = Literal[
    "en-US",
    "en-GB",
    "id-ID",
    "de-DE",
    "es-ES",
    "fr-FR",
    "ja-JP",
    "it-IT",
    "pt-PT",
    "ko-KR",
    "zh-CN",
    "zh-TW",
    "tr-TR",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: LanguageCode) -> str:
    return value
