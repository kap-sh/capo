"""Generated from Smithy shape ``com.amazonaws.connect#EvaluationTranscriptPointsOfInterest``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.evaluation_transcript_point_of_interest

EvaluationTranscriptPointsOfInterest: TypeAlias = list[
    "capo_connect.types.evaluation_transcript_point_of_interest.EvaluationTranscriptPointOfInterest"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EvaluationTranscriptPointsOfInterest:
    import capo_connect.types.evaluation_transcript_point_of_interest

    out: EvaluationTranscriptPointsOfInterest = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.evaluation_transcript_point_of_interest._deserialize_json(
                item
            )
        )
    return out
