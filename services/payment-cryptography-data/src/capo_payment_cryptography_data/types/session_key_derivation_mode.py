"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#SessionKeyDerivationMode``."""

from typing import Literal, TypeAlias

SessionKeyDerivationMode: TypeAlias = Literal[
    "EMV_COMMON_SESSION_KEY",
    "EMV2000",
    "AMEX",
    "MASTERCARD_SESSION_KEY",
    "VISA",
    "UNION_PAY",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SessionKeyDerivationMode) -> str:
    return value
