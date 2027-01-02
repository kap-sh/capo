"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIRecommendationInstanceDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_recommendation_instance_detail

AIRecommendationInstanceDetailList: TypeAlias = list[
    "capo_sagemaker.types.ai_recommendation_instance_detail.AIRecommendationInstanceDetail"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AIRecommendationInstanceDetailList:
    import capo_sagemaker.types.ai_recommendation_instance_detail

    out: AIRecommendationInstanceDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.ai_recommendation_instance_detail._deserialize_aws_json_1_1(
                item
            )
        )
    return out
