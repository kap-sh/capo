"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#DukptEncryptionMode``."""

from typing import Literal, TypeAlias

DukptEncryptionMode: TypeAlias = Literal[
    "ECB",
    "CBC",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DukptEncryptionMode) -> str:
    return value
