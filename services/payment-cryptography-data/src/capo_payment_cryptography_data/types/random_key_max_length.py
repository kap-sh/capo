"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#RandomKeyMaxLength``."""

from typing import Literal, TypeAlias

RandomKeyMaxLength: TypeAlias = Literal[
    "BYTES_8",
    "BYTES_16",
    "BYTES_24",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RandomKeyMaxLength) -> str:
    return value
