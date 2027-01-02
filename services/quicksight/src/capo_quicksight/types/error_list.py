"""Generated from Smithy shape ``com.amazonaws.quicksight#ErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.error_message

ErrorList: TypeAlias = list["capo_quicksight.types.error_message.ErrorMessage"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ErrorList:
    return [item for item in data if item is not None]
