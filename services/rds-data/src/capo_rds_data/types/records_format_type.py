"""Generated from Smithy shape ``com.amazonaws.rdsdata#RecordsFormatType``."""

from typing import Literal, TypeAlias

RecordsFormatType: TypeAlias = Literal[
    "NONE",
    "JSON",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RecordsFormatType) -> str:
    return value
