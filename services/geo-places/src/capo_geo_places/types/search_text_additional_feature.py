"""Generated from Smithy shape ``com.amazonaws.geoplaces#SearchTextAdditionalFeature``."""

from typing import Literal, TypeAlias

SearchTextAdditionalFeature: TypeAlias = Literal[
    "TimeZone",
    "Phonemes",
    "Access",
    "Contact",
    "CrossReferences",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SearchTextAdditionalFeature) -> str:
    return value
