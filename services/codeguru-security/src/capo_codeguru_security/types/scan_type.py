"""Generated from Smithy shape ``com.amazonaws.codegurusecurity#ScanType``."""

from typing import Literal, TypeAlias

ScanType: TypeAlias = Literal[
    "Standard",
    "Express",
]


# --- restJson1 ser/de ---
def serialize_json(value: ScanType) -> str:
    return value
