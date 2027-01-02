"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#MajorKeyDerivationMode``."""

from typing import Literal, TypeAlias

MajorKeyDerivationMode: TypeAlias = Literal[
    "EMV_OPTION_A",
    "EMV_OPTION_B",
]


# --- restJson1 ser/de ---
def _serialize_json(value: MajorKeyDerivationMode) -> str:
    return value
