"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#ZkaEncryptionMode``."""

from typing import Literal, TypeAlias

ZkaEncryptionMode: TypeAlias = Literal["CBC",]


# --- restJson1 ser/de ---
def _serialize_json(value: ZkaEncryptionMode) -> str:
    return value
