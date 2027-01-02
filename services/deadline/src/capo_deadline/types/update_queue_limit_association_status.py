"""Generated from Smithy shape ``com.amazonaws.deadline#UpdateQueueLimitAssociationStatus``."""

from typing import Literal, TypeAlias

UpdateQueueLimitAssociationStatus: TypeAlias = Literal[
    "ACTIVE",
    "STOP_LIMIT_USAGE_AND_COMPLETE_TASKS",
    "STOP_LIMIT_USAGE_AND_CANCEL_TASKS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateQueueLimitAssociationStatus) -> str:
    return value
