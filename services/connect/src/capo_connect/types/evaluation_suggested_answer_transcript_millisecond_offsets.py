"""Generated from Smithy shape ``com.amazonaws.connect#EvaluationSuggestedAnswerTranscriptMillisecondOffsets``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.evaluation_suggested_answer_transcript_millis_offset


class EvaluationSuggestedAnswerTranscriptMillisecondOffsets(TypedDict, closed=True):
    begin_offset_millis: "capo_connect.types.evaluation_suggested_answer_transcript_millis_offset.EvaluationSuggestedAnswerTranscriptMillisOffset"
    """<p>Offset in milliseconds from the beginning of the transcript.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(
    data: dict,
) -> EvaluationSuggestedAnswerTranscriptMillisecondOffsets:
    out: EvaluationSuggestedAnswerTranscriptMillisecondOffsets = {}  # type: ignore[typeddict-item]
    if data.get("BeginOffsetMillis") is not None:
        out["begin_offset_millis"] = data["BeginOffsetMillis"]
    else:
        out["begin_offset_millis"] = 0
    return out
