"""Generated from Smithy shape ``com.amazonaws.mediatailor#RelativePosition``."""

from typing import Literal, TypeAlias

RelativePosition: TypeAlias = Literal[
    "BEFORE_PROGRAM",
    "AFTER_PROGRAM",
]


# --- restJson1 ser/de ---
def serialize_json(value: RelativePosition) -> str:
    return value
