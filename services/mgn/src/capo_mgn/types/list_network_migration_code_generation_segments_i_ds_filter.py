"""Generated from Smithy shape ``com.amazonaws.mgn#ListNetworkMigrationCodeGenerationSegmentsIDsFilter``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.segment_id

ListNetworkMigrationCodeGenerationSegmentsIDsFilter: TypeAlias = list[
    "capo_mgn.types.segment_id.SegmentID"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ListNetworkMigrationCodeGenerationSegmentsIDsFilter) -> list:
    return list(value)
