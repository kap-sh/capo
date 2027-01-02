"""Generated from Smithy shape ``com.amazonaws.iotsitewise#DataSegmentRelationshipSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.data_segment_relationship_summary

DataSegmentRelationshipSummaries: TypeAlias = list[
    "capo_iotsitewise.types.data_segment_relationship_summary.DataSegmentRelationshipSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DataSegmentRelationshipSummaries:
    import capo_iotsitewise.types.data_segment_relationship_summary

    out: DataSegmentRelationshipSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotsitewise.types.data_segment_relationship_summary._deserialize_json(
                item
            )
        )
    return out
