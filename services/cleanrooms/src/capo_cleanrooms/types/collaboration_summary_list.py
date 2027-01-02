"""Generated from Smithy shape ``com.amazonaws.cleanrooms#CollaborationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.collaboration_summary

CollaborationSummaryList: TypeAlias = list[
    "capo_cleanrooms.types.collaboration_summary.CollaborationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CollaborationSummaryList:
    import capo_cleanrooms.types.collaboration_summary

    out: CollaborationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cleanrooms.types.collaboration_summary._deserialize_json(item))
    return out
