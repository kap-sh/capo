"""Generated from Smithy shape ``com.amazonaws.securityhub#RecommendationSteps``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.recommendation_step

RecommendationSteps: TypeAlias = list[
    "capo_securityhub.types.recommendation_step.RecommendationStep"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RecommendationSteps:
    import capo_securityhub.types.recommendation_step

    out: RecommendationSteps = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.recommendation_step._deserialize_json(item))
    return out
