"""Generated from Smithy shape ``com.amazonaws.resiliencehub#ComponentRecommendationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.component_recommendation

ComponentRecommendationList: TypeAlias = list[
    "capo_resiliencehub.types.component_recommendation.ComponentRecommendation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ComponentRecommendationList:
    import capo_resiliencehub.types.component_recommendation

    out: ComponentRecommendationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_resiliencehub.types.component_recommendation._deserialize_json(item)
        )
    return out
