"""Generated from Smithy shape ``com.amazonaws.devopsguru#RecommendationRelatedEvents``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_guru.types.recommendation_related_event

RecommendationRelatedEvents: TypeAlias = list[
    "capo_devops_guru.types.recommendation_related_event.RecommendationRelatedEvent"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RecommendationRelatedEvents:
    import capo_devops_guru.types.recommendation_related_event

    out: RecommendationRelatedEvents = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_devops_guru.types.recommendation_related_event._deserialize_json(item)
        )
    return out
