"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#KeyDerivationFunction``."""

from typing import Literal, TypeAlias

KeyDerivationFunction: TypeAlias = Literal[
    "NIST_SP800",
    "ANSI_X963",
]


# --- restJson1 ser/de ---
def _serialize_json(value: KeyDerivationFunction) -> str:
    return value
