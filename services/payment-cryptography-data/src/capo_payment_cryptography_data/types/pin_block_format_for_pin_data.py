"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#PinBlockFormatForPinData``."""

from typing import Literal, TypeAlias

PinBlockFormatForPinData: TypeAlias = Literal[
    "ISO_FORMAT_0",
    "ISO_FORMAT_1",
    "ISO_FORMAT_3",
    "ISO_FORMAT_4",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PinBlockFormatForPinData) -> str:
    return value
