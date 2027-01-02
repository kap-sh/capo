"""Generated from Smithy shape ``com.amazonaws.appstream#MessageAction``."""

from typing import Literal, TypeAlias

MessageAction: TypeAlias = Literal[
    "SUPPRESS",
    "RESEND",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MessageAction) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: MessageAction) -> str:
    return value
