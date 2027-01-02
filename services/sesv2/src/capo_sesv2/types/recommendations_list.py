"""Generated from Smithy shape ``com.amazonaws.sesv2#RecommendationsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.recommendation

RecommendationsList: TypeAlias = list["capo_sesv2.types.recommendation.Recommendation"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RecommendationsList:
    import capo_sesv2.types.recommendation

    out: RecommendationsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sesv2.types.recommendation._deserialize_json(item))
    return out
