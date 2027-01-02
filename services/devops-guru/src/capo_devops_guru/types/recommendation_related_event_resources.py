"""Generated from Smithy shape ``com.amazonaws.devopsguru#RecommendationRelatedEventResources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_guru.types.recommendation_related_event_resource

RecommendationRelatedEventResources: TypeAlias = list[
    "capo_devops_guru.types.recommendation_related_event_resource.RecommendationRelatedEventResource"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RecommendationRelatedEventResources:
    import capo_devops_guru.types.recommendation_related_event_resource

    out: RecommendationRelatedEventResources = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_devops_guru.types.recommendation_related_event_resource._deserialize_json(
                item
            )
        )
    return out
