"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#UpdateDataRetentionOperation``."""

from typing import Literal, TypeAlias

UpdateDataRetentionOperation: TypeAlias = Literal[
    "INCREASE_DATA_RETENTION",
    "DECREASE_DATA_RETENTION",
]


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateDataRetentionOperation) -> str:
    return value
