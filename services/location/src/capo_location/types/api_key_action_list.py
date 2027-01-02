"""Generated from Smithy shape ``com.amazonaws.location#ApiKeyActionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_location.types.api_key_action

ApiKeyActionList: TypeAlias = list["capo_location.types.api_key_action.ApiKeyAction"]


# --- restJson1 ser/de ---
def _serialize_json(value: ApiKeyActionList) -> list:
    return list(value)


def _deserialize_json(data: list) -> ApiKeyActionList:
    return [item for item in data if item is not None]
