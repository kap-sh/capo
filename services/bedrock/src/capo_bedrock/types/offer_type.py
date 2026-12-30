"""Generated from Smithy shape ``com.amazonaws.bedrock#OfferType``."""

from typing import Literal, TypeAlias

OfferType: TypeAlias = Literal[
    "ALL",
    "PUBLIC",
]


# --- restJson1 ser/de ---
def serialize_json(value: OfferType) -> str:
    return value
