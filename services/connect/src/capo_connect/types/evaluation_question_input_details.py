"""Generated from Smithy shape ``com.amazonaws.connect#EvaluationQuestionInputDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.evaluation_transcript_type


class EvaluationQuestionInputDetails(TypedDict, closed=True):
    transcript_type: NotRequired[
        "capo_connect.types.evaluation_transcript_type.EvaluationTranscriptType"
    ]
    """<p>Transcript type.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EvaluationQuestionInputDetails:
    out: EvaluationQuestionInputDetails = {}  # type: ignore[typeddict-item]
    if data.get("TranscriptType") is not None:
        import capo_connect.types.evaluation_transcript_type

        out["transcript_type"] = (
            capo_connect.types.evaluation_transcript_type._deserialize_json(
                data["TranscriptType"]
            )
        )
    return out
