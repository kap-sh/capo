"""Generated from Smithy shape ``com.amazonaws.resiliencehub#AlarmReferenceIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.string500

AlarmReferenceIdList: TypeAlias = list["capo_resiliencehub.types.string500.String500"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AlarmReferenceIdList:
    return [item for item in data if item is not None]
