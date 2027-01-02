"""Generated from Smithy shape ``com.amazonaws.connectcontactlens#RealtimeContactAnalysisSegments``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect_contact_lens.types.realtime_contact_analysis_segment

RealtimeContactAnalysisSegments: TypeAlias = list[
    "capo_connect_contact_lens.types.realtime_contact_analysis_segment.RealtimeContactAnalysisSegment"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RealtimeContactAnalysisSegments:
    import capo_connect_contact_lens.types.realtime_contact_analysis_segment

    out: RealtimeContactAnalysisSegments = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect_contact_lens.types.realtime_contact_analysis_segment._deserialize_json(
                item
            )
        )
    return out
