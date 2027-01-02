"""Generated from Smithy shape ``com.amazonaws.geoplaces#SuggestAdditionalFeature``."""

from typing import Literal, TypeAlias

SuggestAdditionalFeature: TypeAlias = Literal[
    "Core",
    "TimeZone",
    "Phonemes",
    "Access",
    "CrossReferences",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SuggestAdditionalFeature) -> str:
    return value
