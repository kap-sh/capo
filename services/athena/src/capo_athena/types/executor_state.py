"""Generated from Smithy shape ``com.amazonaws.athena#ExecutorState``."""

from typing import Literal, TypeAlias, cast

ExecutorState: TypeAlias = Literal[
    "CREATING",
    "CREATED",
    "REGISTERED",
    "TERMINATING",
    "TERMINATED",
    "FAILED",
]


# --- restJson1 ser/de ---
def serialize_json(value: ExecutorState) -> str:
    return value


def deserialize_json(data: str) -> ExecutorState:
    return cast(ExecutorState, data)
