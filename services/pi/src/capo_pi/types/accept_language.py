"""Generated from Smithy shape ``com.amazonaws.pi#AcceptLanguage``."""

from typing import Literal, TypeAlias

AcceptLanguage: TypeAlias = Literal["EN_US",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AcceptLanguage) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AcceptLanguage) -> str:
    return value
