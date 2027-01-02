"""Generated from Smithy shape ``com.amazonaws.qbusiness#ErrorCode``."""

from typing import Literal, TypeAlias, cast

ErrorCode: TypeAlias = Literal[
    "InternalError",
    "InvalidRequest",
    "ResourceInactive",
    "ResourceNotFound",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ErrorCode:
    return cast(ErrorCode, data)
