"""Generated from Smithy shape ``com.amazonaws.bedrock#FineTuningJobStatus``."""

from typing import Literal, TypeAlias

FineTuningJobStatus: TypeAlias = Literal[
    "InProgress",
    "Completed",
    "Failed",
    "Stopping",
    "Stopped",
]


# --- restJson1 ser/de ---
def _serialize_json(value: FineTuningJobStatus) -> str:
    return value
