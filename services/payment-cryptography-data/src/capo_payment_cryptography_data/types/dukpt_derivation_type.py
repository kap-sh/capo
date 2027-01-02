"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#DukptDerivationType``."""

from typing import Literal, TypeAlias

DukptDerivationType: TypeAlias = Literal[
    "TDES_2KEY",
    "TDES_3KEY",
    "AES_128",
    "AES_192",
    "AES_256",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DukptDerivationType) -> str:
    return value
