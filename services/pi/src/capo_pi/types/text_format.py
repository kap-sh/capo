"""Generated from Smithy shape ``com.amazonaws.pi#TextFormat``."""

from typing import Literal, TypeAlias

TextFormat: TypeAlias = Literal[
    "PLAIN_TEXT",
    "MARKDOWN",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TextFormat) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TextFormat) -> str:
    return value
