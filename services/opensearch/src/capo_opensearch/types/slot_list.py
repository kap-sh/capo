"""Generated from Smithy shape ``com.amazonaws.opensearch#SlotList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.long

SlotList: TypeAlias = list["capo_opensearch.types.long.Long"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SlotList:
    return [item for item in data if item is not None]
