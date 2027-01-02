"""Generated from Smithy shape ``com.amazonaws.imagebuilder#Ownership``."""

from typing import Literal, TypeAlias

Ownership: TypeAlias = Literal[
    "Self",
    "Shared",
    "Amazon",
    "ThirdParty",
    "AWSMarketplace",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Ownership) -> str:
    return value
