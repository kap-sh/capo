"""Generated from Smithy shape ``com.amazonaws.sagemakertrainingsessionruntime#StopReason``."""

from typing import Literal, TypeAlias, cast

StopReason: TypeAlias = Literal[
    "stop",
    "length",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> StopReason:
    return cast(StopReason, data)
