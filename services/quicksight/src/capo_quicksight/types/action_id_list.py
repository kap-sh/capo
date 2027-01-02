"""Generated from Smithy shape ``com.amazonaws.quicksight#ActionIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.action_id

ActionIdList: TypeAlias = list["capo_quicksight.types.action_id.ActionId"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ActionIdList:
    return [item for item in data if item is not None]
