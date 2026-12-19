"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#KeyCheckValueAlgorithm``."""

from typing import Literal, TypeAlias, cast

KeyCheckValueAlgorithm: TypeAlias = Literal[
    "CMAC",
    "ANSI_X9_24",
    "HMAC",
    "SHA_1",
]


# --- restJson1 ser/de ---
def serialize_json(value: KeyCheckValueAlgorithm) -> str:
    return value


def deserialize_json(data: str) -> KeyCheckValueAlgorithm:
    return cast(KeyCheckValueAlgorithm, data)
