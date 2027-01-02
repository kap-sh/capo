"""Generated from Smithy shape ``com.amazonaws.devopsguru#RecommendationRelatedAnomalyResources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_guru.types.recommendation_related_anomaly_resource

RecommendationRelatedAnomalyResources: TypeAlias = list[
    "capo_devops_guru.types.recommendation_related_anomaly_resource.RecommendationRelatedAnomalyResource"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RecommendationRelatedAnomalyResources:
    import capo_devops_guru.types.recommendation_related_anomaly_resource

    out: RecommendationRelatedAnomalyResources = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_devops_guru.types.recommendation_related_anomaly_resource._deserialize_json(
                item
            )
        )
    return out
