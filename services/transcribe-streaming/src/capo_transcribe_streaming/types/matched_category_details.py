"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#MatchedCategoryDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transcribe_streaming.types.points_of_interest
    import capo_transcribe_streaming.types.string

MatchedCategoryDetails: TypeAlias = dict[
    "capo_transcribe_streaming.types.string.String",
    "capo_transcribe_streaming.types.points_of_interest.PointsOfInterest",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MatchedCategoryDetails:
    out: MatchedCategoryDetails = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_transcribe_streaming.types.points_of_interest

        out[key] = capo_transcribe_streaming.types.points_of_interest._deserialize_json(
            value
        )
    return out
