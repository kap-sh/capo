"""Generated from Smithy shape ``com.amazonaws.athena#ExecutorType``."""

from typing import Literal, TypeAlias, cast

ExecutorType: TypeAlias = Literal[
    "COORDINATOR",
    "GATEWAY",
    "WORKER",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ExecutorType:
    return cast(ExecutorType, data)
