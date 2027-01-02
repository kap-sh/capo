"""Generated from Smithy shape ``com.amazonaws.iotsitewise#ComputationModelIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.id

ComputationModelIdList: TypeAlias = list["capo_iotsitewise.types.id.ID"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ComputationModelIdList:
    return [item for item in data if item is not None]
