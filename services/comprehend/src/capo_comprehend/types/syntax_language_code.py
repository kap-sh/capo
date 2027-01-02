"""Generated from Smithy shape ``com.amazonaws.comprehend#SyntaxLanguageCode``."""

from typing import Literal, TypeAlias

SyntaxLanguageCode: TypeAlias = Literal[
    "en",
    "es",
    "fr",
    "de",
    "it",
    "pt",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SyntaxLanguageCode) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SyntaxLanguageCode) -> str:
    return value
