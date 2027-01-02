"""Generated from Smithy shape ``com.amazonaws.entityresolution#ProcessingType``."""

from typing import Literal, TypeAlias

ProcessingType: TypeAlias = Literal[
    "CONSISTENT",
    "EVENTUAL",
    "EVENTUAL_NO_LOOKUP",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ProcessingType) -> str:
    return value
