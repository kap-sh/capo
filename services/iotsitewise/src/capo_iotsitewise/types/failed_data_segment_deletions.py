"""Generated from Smithy shape ``com.amazonaws.iotsitewise#FailedDataSegmentDeletions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.failed_data_segment_deletion

FailedDataSegmentDeletions: TypeAlias = list[
    "capo_iotsitewise.types.failed_data_segment_deletion.FailedDataSegmentDeletion"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FailedDataSegmentDeletions:
    import capo_iotsitewise.types.failed_data_segment_deletion

    out: FailedDataSegmentDeletions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotsitewise.types.failed_data_segment_deletion._deserialize_json(item)
        )
    return out
