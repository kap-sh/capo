"""Generated from Smithy shape ``com.amazonaws.connect#RehydrationType``."""

from typing import Literal, TypeAlias

RehydrationType: TypeAlias = Literal[
    "ENTIRE_PAST_SESSION",
    "FROM_SEGMENT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RehydrationType) -> str:
    return value
