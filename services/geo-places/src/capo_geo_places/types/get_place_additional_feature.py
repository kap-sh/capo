"""Generated from Smithy shape ``com.amazonaws.geoplaces#GetPlaceAdditionalFeature``."""

from typing import Literal, TypeAlias

GetPlaceAdditionalFeature: TypeAlias = Literal[
    "TimeZone",
    "Phonemes",
    "Access",
    "Contact",
    "SecondaryAddresses",
    "CrossReferences",
]


# --- restJson1 ser/de ---
def _serialize_json(value: GetPlaceAdditionalFeature) -> str:
    return value
