"""Generated from Smithy shape ``com.amazonaws.cleanrooms#CollaborationChangeRequestSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.collaboration_change_request_summary

CollaborationChangeRequestSummaryList: TypeAlias = list[
    "capo_cleanrooms.types.collaboration_change_request_summary.CollaborationChangeRequestSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CollaborationChangeRequestSummaryList:
    import capo_cleanrooms.types.collaboration_change_request_summary

    out: CollaborationChangeRequestSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanrooms.types.collaboration_change_request_summary._deserialize_json(
                item
            )
        )
    return out
