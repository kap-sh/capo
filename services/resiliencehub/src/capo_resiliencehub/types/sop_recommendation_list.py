"""Generated from Smithy shape ``com.amazonaws.resiliencehub#SopRecommendationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.sop_recommendation

SopRecommendationList: TypeAlias = list[
    "capo_resiliencehub.types.sop_recommendation.SopRecommendation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SopRecommendationList:
    import capo_resiliencehub.types.sop_recommendation

    out: SopRecommendationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_resiliencehub.types.sop_recommendation._deserialize_json(item))
    return out
