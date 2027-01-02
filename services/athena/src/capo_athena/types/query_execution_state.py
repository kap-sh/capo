"""Generated from Smithy shape ``com.amazonaws.athena#QueryExecutionState``."""

from typing import Literal, TypeAlias, cast

QueryExecutionState: TypeAlias = Literal[
    "QUEUED",
    "RUNNING",
    "SUCCEEDED",
    "FAILED",
    "CANCELLED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> QueryExecutionState:
    return cast(QueryExecutionState, data)
