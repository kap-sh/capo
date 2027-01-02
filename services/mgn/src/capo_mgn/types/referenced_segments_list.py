"""Generated from Smithy shape ``com.amazonaws.mgn#referencedSegmentsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.segment_id

referencedSegmentsList: TypeAlias = list["capo_mgn.types.segment_id.SegmentID"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> referencedSegmentsList:
    return [item for item in data if item is not None]
