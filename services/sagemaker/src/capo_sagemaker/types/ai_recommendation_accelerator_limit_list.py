"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIRecommendationAcceleratorLimitList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_recommendation_accelerator_limit

AIRecommendationAcceleratorLimitList: TypeAlias = list[
    "capo_sagemaker.types.ai_recommendation_accelerator_limit.AIRecommendationAcceleratorLimit"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AIRecommendationAcceleratorLimitList) -> list:
    import capo_sagemaker.types.ai_recommendation_accelerator_limit

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.ai_recommendation_accelerator_limit._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> AIRecommendationAcceleratorLimitList:
    import capo_sagemaker.types.ai_recommendation_accelerator_limit

    out: AIRecommendationAcceleratorLimitList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.ai_recommendation_accelerator_limit._deserialize_aws_json_1_1(
                item
            )
        )
    return out
