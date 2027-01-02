"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#DukptKeyVariant``."""

from typing import Literal, TypeAlias

DukptKeyVariant: TypeAlias = Literal[
    "BIDIRECTIONAL",
    "REQUEST",
    "RESPONSE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DukptKeyVariant) -> str:
    return value
