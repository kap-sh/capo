"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#EmvEncryptionMode``."""

from typing import Literal, TypeAlias

EmvEncryptionMode: TypeAlias = Literal[
    "ECB",
    "CBC",
]


# --- restJson1 ser/de ---
def _serialize_json(value: EmvEncryptionMode) -> str:
    return value
