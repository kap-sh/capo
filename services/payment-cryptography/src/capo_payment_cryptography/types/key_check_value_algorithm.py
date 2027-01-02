"""Generated from Smithy shape ``com.amazonaws.paymentcryptography#KeyCheckValueAlgorithm``."""

from typing import Literal, TypeAlias, cast

KeyCheckValueAlgorithm: TypeAlias = Literal[
    "CMAC",
    "ANSI_X9_24",
    "HMAC",
    "SHA_1",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: KeyCheckValueAlgorithm) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> KeyCheckValueAlgorithm:
    return cast(KeyCheckValueAlgorithm, data)
