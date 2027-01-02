"""Generated from Smithy shape ``com.amazonaws.devopsguru#RecommendationRelatedAnomalies``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_guru.types.recommendation_related_anomaly

RecommendationRelatedAnomalies: TypeAlias = list[
    "capo_devops_guru.types.recommendation_related_anomaly.RecommendationRelatedAnomaly"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RecommendationRelatedAnomalies:
    import capo_devops_guru.types.recommendation_related_anomaly

    out: RecommendationRelatedAnomalies = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_devops_guru.types.recommendation_related_anomaly._deserialize_json(
                item
            )
        )
    return out
