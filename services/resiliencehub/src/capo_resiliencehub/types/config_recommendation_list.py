"""Generated from Smithy shape ``com.amazonaws.resiliencehub#ConfigRecommendationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.config_recommendation

ConfigRecommendationList: TypeAlias = list[
    "capo_resiliencehub.types.config_recommendation.ConfigRecommendation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConfigRecommendationList:
    import capo_resiliencehub.types.config_recommendation

    out: ConfigRecommendationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_resiliencehub.types.config_recommendation._deserialize_json(item)
        )
    return out
