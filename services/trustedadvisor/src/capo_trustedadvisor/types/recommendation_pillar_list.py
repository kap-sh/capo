"""Generated from Smithy shape ``com.amazonaws.trustedadvisor#RecommendationPillarList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_trustedadvisor.types.recommendation_pillar

RecommendationPillarList: TypeAlias = list[
    "capo_trustedadvisor.types.recommendation_pillar.RecommendationPillar"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RecommendationPillarList:
    import capo_trustedadvisor.types.recommendation_pillar

    out: RecommendationPillarList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_trustedadvisor.types.recommendation_pillar._deserialize_json(item)
        )
    return out
