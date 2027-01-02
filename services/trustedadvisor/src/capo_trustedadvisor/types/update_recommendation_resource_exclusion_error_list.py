"""Generated from Smithy shape ``com.amazonaws.trustedadvisor#UpdateRecommendationResourceExclusionErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_trustedadvisor.types.update_recommendation_resource_exclusion_error

UpdateRecommendationResourceExclusionErrorList: TypeAlias = list[
    "capo_trustedadvisor.types.update_recommendation_resource_exclusion_error.UpdateRecommendationResourceExclusionError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UpdateRecommendationResourceExclusionErrorList:
    import capo_trustedadvisor.types.update_recommendation_resource_exclusion_error

    out: UpdateRecommendationResourceExclusionErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_trustedadvisor.types.update_recommendation_resource_exclusion_error._deserialize_json(
                item
            )
        )
    return out
