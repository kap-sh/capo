"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIRecommendationPriceFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_recommendation_price_filter

AIRecommendationPriceFilterList: TypeAlias = list[
    "capo_sagemaker.types.ai_recommendation_price_filter.AIRecommendationPriceFilter"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AIRecommendationPriceFilterList:
    import capo_sagemaker.types.ai_recommendation_price_filter

    out: AIRecommendationPriceFilterList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.ai_recommendation_price_filter._deserialize_aws_json_1_1(
                item
            )
        )
    return out
