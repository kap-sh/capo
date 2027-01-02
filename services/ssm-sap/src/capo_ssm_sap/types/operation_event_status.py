"""Generated from Smithy shape ``com.amazonaws.ssmsap#OperationEventStatus``."""

from typing import Literal, TypeAlias, cast

OperationEventStatus: TypeAlias = Literal[
    "IN_PROGRESS",
    "COMPLETED",
    "FAILED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> OperationEventStatus:
    return cast(OperationEventStatus, data)
