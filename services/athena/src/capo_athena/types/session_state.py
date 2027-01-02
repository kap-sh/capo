"""Generated from Smithy shape ``com.amazonaws.athena#SessionState``."""

from typing import Literal, TypeAlias, cast

SessionState: TypeAlias = Literal[
    "CREATING",
    "CREATED",
    "IDLE",
    "BUSY",
    "TERMINATING",
    "TERMINATED",
    "DEGRADED",
    "FAILED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SessionState) -> str:
    return value


def _deserialize_json(data: str) -> SessionState:
    return cast(SessionState, data)
