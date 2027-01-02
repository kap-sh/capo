"""Generated from Smithy shape ``com.amazonaws.paymentcryptography#KeyClass``."""

from typing import Literal, TypeAlias, cast

KeyClass: TypeAlias = Literal[
    "SYMMETRIC_KEY",
    "ASYMMETRIC_KEY_PAIR",
    "PRIVATE_KEY",
    "PUBLIC_KEY",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: KeyClass) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> KeyClass:
    return cast(KeyClass, data)
