"""Generated from Smithy shape ``com.amazonaws.bedrock#ErrorMessages``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.error_message

ErrorMessages: TypeAlias = list["capo_bedrock.types.error_message.ErrorMessage"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ErrorMessages:
    return [item for item in data if item is not None]
