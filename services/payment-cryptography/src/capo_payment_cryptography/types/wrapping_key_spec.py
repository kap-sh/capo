"""Generated from Smithy shape ``com.amazonaws.paymentcryptography#WrappingKeySpec``."""

from typing import Literal, TypeAlias

WrappingKeySpec: TypeAlias = Literal[
    "RSA_OAEP_SHA_256",
    "RSA_OAEP_SHA_512",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: WrappingKeySpec) -> str:
    return value
