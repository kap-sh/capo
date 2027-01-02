"""Generated from Smithy shape ``com.amazonaws.lambda#DurableExecutionJobStatus``."""

from typing import Literal, TypeAlias, cast

DurableExecutionJobStatus: TypeAlias = Literal[
    "IN_PROGRESS",
    "CANCELLING",
    "CANCELLED",
    "COMPLETED",
    "FAILED",
    "TIMED_OUT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DurableExecutionJobStatus) -> str:
    return value


def _deserialize_json(data: str) -> DurableExecutionJobStatus:
    return cast(DurableExecutionJobStatus, data)
