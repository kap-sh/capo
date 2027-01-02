"""Generated from Smithy shape ``com.amazonaws.connect#EvaluationTranscriptPointOfInterest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.evaluation_suggested_answer_transcript_millisecond_offsets
    import capo_connect.types.evaluation_suggested_answer_transcript_segment


class EvaluationTranscriptPointOfInterest(TypedDict, closed=True):
    millisecond_offsets: NotRequired[
        "capo_connect.types.evaluation_suggested_answer_transcript_millisecond_offsets.EvaluationSuggestedAnswerTranscriptMillisecondOffsets"
    ]
    """<p>Offset in milliseconds from the beginning of transcript.</p>"""
    transcript_segment: NotRequired[
        "capo_connect.types.evaluation_suggested_answer_transcript_segment.EvaluationSuggestedAnswerTranscriptSegment"
    ]
    """<p>Segment of transcript.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EvaluationTranscriptPointOfInterest:
    out: EvaluationTranscriptPointOfInterest = {}  # type: ignore[typeddict-item]
    if data.get("MillisecondOffsets") is not None:
        import capo_connect.types.evaluation_suggested_answer_transcript_millisecond_offsets

        out["millisecond_offsets"] = (
            capo_connect.types.evaluation_suggested_answer_transcript_millisecond_offsets._deserialize_json(
                data["MillisecondOffsets"]
            )
        )
    if data.get("TranscriptSegment") is not None:
        out["transcript_segment"] = data["TranscriptSegment"]
    return out
