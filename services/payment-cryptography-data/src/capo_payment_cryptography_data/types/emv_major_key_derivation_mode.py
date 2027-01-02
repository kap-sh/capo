"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#EmvMajorKeyDerivationMode``."""

from typing import Literal, TypeAlias

EmvMajorKeyDerivationMode: TypeAlias = Literal[
    "EMV_OPTION_A",
    "EMV_OPTION_B",
]


# --- restJson1 ser/de ---
def _serialize_json(value: EmvMajorKeyDerivationMode) -> str:
    return value
