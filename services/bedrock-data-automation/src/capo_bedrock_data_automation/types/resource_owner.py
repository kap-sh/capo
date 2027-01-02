"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomation#ResourceOwner``."""

from typing import Literal, TypeAlias

"""Resource Owner"""
ResourceOwner: TypeAlias = Literal[
    "SERVICE",
    "ACCOUNT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceOwner) -> str:
    return value
