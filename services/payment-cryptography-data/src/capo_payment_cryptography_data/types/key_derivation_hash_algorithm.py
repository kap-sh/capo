"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#KeyDerivationHashAlgorithm``."""

from typing import Literal, TypeAlias

KeyDerivationHashAlgorithm: TypeAlias = Literal[
    "SHA_256",
    "SHA_384",
    "SHA_512",
]


# --- restJson1 ser/de ---
def _serialize_json(value: KeyDerivationHashAlgorithm) -> str:
    return value
