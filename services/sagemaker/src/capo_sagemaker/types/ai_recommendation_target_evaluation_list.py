"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIRecommendationTargetEvaluationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_recommendation_target_evaluation

AIRecommendationTargetEvaluationList: TypeAlias = list[
    "capo_sagemaker.types.ai_recommendation_target_evaluation.AIRecommendationTargetEvaluation"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AIRecommendationTargetEvaluationList:
    import capo_sagemaker.types.ai_recommendation_target_evaluation

    out: AIRecommendationTargetEvaluationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.ai_recommendation_target_evaluation._deserialize_aws_json_1_1(
                item
            )
        )
    return out
