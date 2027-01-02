"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#EncryptionMode``."""

from typing import Literal, TypeAlias

EncryptionMode: TypeAlias = Literal[
    "ECB",
    "CBC",
    "CFB",
    "CFB1",
    "CFB8",
    "CFB64",
    "CFB128",
    "OFB",
]


# --- restJson1 ser/de ---
def _serialize_json(value: EncryptionMode) -> str:
    return value
