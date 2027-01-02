"""Generated from Smithy shape ``com.amazonaws.geoplaces#SearchNearbyAdditionalFeature``."""

from typing import Literal, TypeAlias

SearchNearbyAdditionalFeature: TypeAlias = Literal[
    "TimeZone",
    "Phonemes",
    "Access",
    "Contact",
    "CrossReferences",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SearchNearbyAdditionalFeature) -> str:
    return value
