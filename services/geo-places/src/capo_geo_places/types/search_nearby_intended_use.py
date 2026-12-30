"""Generated from Smithy shape ``com.amazonaws.geoplaces#SearchNearbyIntendedUse``."""

from typing import Literal, TypeAlias

SearchNearbyIntendedUse: TypeAlias = Literal[
    "SingleUse",
    "Storage",
]


# --- restJson1 ser/de ---
def serialize_json(value: SearchNearbyIntendedUse) -> str:
    return value
