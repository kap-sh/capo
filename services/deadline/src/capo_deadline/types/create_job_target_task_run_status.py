"""Generated from Smithy shape ``com.amazonaws.deadline#CreateJobTargetTaskRunStatus``."""

from typing import Literal, TypeAlias

CreateJobTargetTaskRunStatus: TypeAlias = Literal[
    "READY",
    "SUSPENDED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: CreateJobTargetTaskRunStatus) -> str:
    return value
