"""Generated from Smithy shape ``com.amazonaws.connect#RealTimeContactAnalysisTranscriptItemsWithContent``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.real_time_contact_analysis_transcript_item_with_content

RealTimeContactAnalysisTranscriptItemsWithContent: TypeAlias = list[
    "capo_connect.types.real_time_contact_analysis_transcript_item_with_content.RealTimeContactAnalysisTranscriptItemWithContent"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RealTimeContactAnalysisTranscriptItemsWithContent:
    import capo_connect.types.real_time_contact_analysis_transcript_item_with_content

    out: RealTimeContactAnalysisTranscriptItemsWithContent = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.real_time_contact_analysis_transcript_item_with_content._deserialize_json(
                item
            )
        )
    return out
