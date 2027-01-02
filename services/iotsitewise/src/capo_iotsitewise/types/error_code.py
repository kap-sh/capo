"""Generated from Smithy shape ``com.amazonaws.iotsitewise#ErrorCode``."""

from typing import Literal, TypeAlias, cast

ErrorCode: TypeAlias = Literal[
    "VALIDATION_ERROR",
    "INTERNAL_FAILURE",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ErrorCode:
    return cast(ErrorCode, data)
