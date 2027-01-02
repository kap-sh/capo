"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#PinBlockLengthPosition``."""

from typing import Literal, TypeAlias

PinBlockLengthPosition: TypeAlias = Literal[
    "NONE",
    "FRONT_OF_PIN_BLOCK",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PinBlockLengthPosition) -> str:
    return value
