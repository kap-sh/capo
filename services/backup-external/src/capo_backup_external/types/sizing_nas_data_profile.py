"""Generated from Smithy shape ``com.amazonaws.backupexternal#SizingNasDataProfile``."""

from typing import Literal, TypeAlias

SizingNasDataProfile: TypeAlias = Literal[
    "STANDARD",
    "STRUCTURED",
    "NON_DEDUPABLE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SizingNasDataProfile) -> str:
    return value
