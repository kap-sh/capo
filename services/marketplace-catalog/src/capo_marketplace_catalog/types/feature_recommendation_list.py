"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#FeatureRecommendationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.feature_recommendation

FeatureRecommendationList: TypeAlias = list[
    "capo_marketplace_catalog.types.feature_recommendation.FeatureRecommendation"
]


# --- restJson1 ser/de ---
def serialize_json(value: FeatureRecommendationList) -> list:
    import capo_marketplace_catalog.types.feature_recommendation

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_catalog.types.feature_recommendation.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> FeatureRecommendationList:
    import capo_marketplace_catalog.types.feature_recommendation

    out: FeatureRecommendationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_catalog.types.feature_recommendation.deserialize_json(item)
        )
    return out
