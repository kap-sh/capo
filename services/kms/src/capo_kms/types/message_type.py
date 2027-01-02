"""Generated from Smithy shape ``com.amazonaws.kms#MessageType``."""

from typing import Literal, TypeAlias

MessageType: TypeAlias = Literal[
    "RAW",
    "DIGEST",
    "EXTERNAL_MU",
    "PRE_HASH",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MessageType) -> str:
    return value
