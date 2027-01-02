"""Generated from Smithy shape ``com.amazonaws.connect#RealTimeContactAnalysisTranscriptItemsWithCharacterOffsets``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.real_time_contact_analysis_transcript_item_with_character_offsets

RealTimeContactAnalysisTranscriptItemsWithCharacterOffsets: TypeAlias = list[
    "capo_connect.types.real_time_contact_analysis_transcript_item_with_character_offsets.RealTimeContactAnalysisTranscriptItemWithCharacterOffsets"
]


# --- restJson1 ser/de ---
def _deserialize_json(
    data: list,
) -> RealTimeContactAnalysisTranscriptItemsWithCharacterOffsets:
    import capo_connect.types.real_time_contact_analysis_transcript_item_with_character_offsets

    out: RealTimeContactAnalysisTranscriptItemsWithCharacterOffsets = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.real_time_contact_analysis_transcript_item_with_character_offsets._deserialize_json(
                item
            )
        )
    return out
