"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#OwnershipType``."""

from typing import Literal, TypeAlias

OwnershipType: TypeAlias = Literal[
    "SELF",
    "SHARED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: OwnershipType) -> str:
    return value
