"""Generated from Smithy shape ``com.amazonaws.ssmsap#BackintMode``."""

from typing import Literal, TypeAlias

BackintMode: TypeAlias = Literal["AWSBackup",]


# --- restJson1 ser/de ---
def _serialize_json(value: BackintMode) -> str:
    return value
