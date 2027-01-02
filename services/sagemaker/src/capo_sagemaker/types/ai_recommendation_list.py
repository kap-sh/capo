"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIRecommendationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_recommendation

AIRecommendationList: TypeAlias = list[
    "capo_sagemaker.types.ai_recommendation.AIRecommendation"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AIRecommendationList:
    import capo_sagemaker.types.ai_recommendation

    out: AIRecommendationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.ai_recommendation._deserialize_aws_json_1_1(item)
        )
    return out
