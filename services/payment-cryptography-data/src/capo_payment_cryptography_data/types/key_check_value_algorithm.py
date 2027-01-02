"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#KeyCheckValueAlgorithm``."""

from typing import Literal, TypeAlias

KeyCheckValueAlgorithm: TypeAlias = Literal[
    "CMAC",
    "ANSI_X9_24",
    "HMAC",
    "SHA_1",
]


# --- restJson1 ser/de ---
def _serialize_json(value: KeyCheckValueAlgorithm) -> str:
    return value
