"""Generated from Smithy shape ``com.amazonaws.cleanrooms#JobType``."""

from typing import Literal, TypeAlias

JobType: TypeAlias = Literal[
    "BATCH",
    "INCREMENTAL",
    "DELETE_ONLY",
]


# --- restJson1 ser/de ---
def _serialize_json(value: JobType) -> str:
    return value
