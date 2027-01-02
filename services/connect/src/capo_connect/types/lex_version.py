"""Generated from Smithy shape ``com.amazonaws.connect#LexVersion``."""

from typing import Literal, TypeAlias

LexVersion: TypeAlias = Literal[
    "V1",
    "V2",
]


# --- restJson1 ser/de ---
def _serialize_json(value: LexVersion) -> str:
    return value
