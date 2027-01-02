"""Generated from Smithy shape ``com.amazonaws.applicationsignals#DetailLevel``."""

from typing import Literal, TypeAlias

DetailLevel: TypeAlias = Literal[
    "BRIEF",
    "DETAILED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DetailLevel) -> str:
    return value
