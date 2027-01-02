"""Generated from Smithy shape ``com.amazonaws.connect#RealTimeContactAnalysisPointOfInterest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.real_time_contact_analysis_transcript_items_with_character_offsets


class RealTimeContactAnalysisPointOfInterest(TypedDict, closed=True):
    transcript_items: NotRequired[
        "capo_connect.types.real_time_contact_analysis_transcript_items_with_character_offsets.RealTimeContactAnalysisTranscriptItemsWithCharacterOffsets"
    ]
    """<p>List of the transcript items (segments) that are associated with a given point of interest. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RealTimeContactAnalysisPointOfInterest:
    out: RealTimeContactAnalysisPointOfInterest = {}  # type: ignore[typeddict-item]
    if data.get("TranscriptItems") is not None:
        import capo_connect.types.real_time_contact_analysis_transcript_items_with_character_offsets

        out["transcript_items"] = (
            capo_connect.types.real_time_contact_analysis_transcript_items_with_character_offsets._deserialize_json(
                data["TranscriptItems"]
            )
        )
    return out
