"""Generated from Smithy shape ``com.amazonaws.rdsdata#LongReturnType``."""

from typing import Literal, TypeAlias

LongReturnType: TypeAlias = Literal[
    "STRING",
    "LONG",
]


# --- restJson1 ser/de ---
def _serialize_json(value: LongReturnType) -> str:
    return value
