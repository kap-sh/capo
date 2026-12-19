"""Generated from Smithy shape ``com.amazonaws.paymentcryptography#KeyOrigin``."""

from typing import Literal, TypeAlias, cast

"""Defines the source of a key"""
KeyOrigin: TypeAlias = Literal[
    "EXTERNAL",
    "AWS_PAYMENT_CRYPTOGRAPHY",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: KeyOrigin) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> KeyOrigin:
    return cast(KeyOrigin, data)
