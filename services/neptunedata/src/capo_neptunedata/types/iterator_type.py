"""Generated from Smithy shape ``com.amazonaws.neptunedata#IteratorType``."""

from typing import Literal, TypeAlias

IteratorType: TypeAlias = Literal[
    "AT_SEQUENCE_NUMBER",
    "AFTER_SEQUENCE_NUMBER",
    "TRIM_HORIZON",
    "LATEST",
]


# --- restJson1 ser/de ---
def _serialize_json(value: IteratorType) -> str:
    return value
