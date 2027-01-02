"""Generated from Smithy shape ``com.amazonaws.deadline#UpdatedWorkerStatus``."""

from typing import Literal, TypeAlias

UpdatedWorkerStatus: TypeAlias = Literal[
    "STARTED",
    "STOPPING",
    "STOPPED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: UpdatedWorkerStatus) -> str:
    return value
