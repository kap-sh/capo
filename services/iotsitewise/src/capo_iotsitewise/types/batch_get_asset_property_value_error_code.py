"""Generated from Smithy shape ``com.amazonaws.iotsitewise#BatchGetAssetPropertyValueErrorCode``."""

from typing import Literal, TypeAlias, cast

BatchGetAssetPropertyValueErrorCode: TypeAlias = Literal[
    "ResourceNotFoundException",
    "InvalidRequestException",
    "AccessDeniedException",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> BatchGetAssetPropertyValueErrorCode:
    return cast(BatchGetAssetPropertyValueErrorCode, data)
