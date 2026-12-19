"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIRecommendationTargetEvaluationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_recommendation_target_evaluation

AIRecommendationTargetEvaluationList: TypeAlias = list[
    "capo_sagemaker.types.ai_recommendation_target_evaluation.AIRecommendationTargetEvaluation"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AIRecommendationTargetEvaluationList) -> list:
    import capo_sagemaker.types.ai_recommendation_target_evaluation

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.ai_recommendation_target_evaluation.serialize_aws_json_1_1(
                item
            )
        )
    return out


def deserialize_aws_json_1_1(data: list) -> AIRecommendationTargetEvaluationList:
    import capo_sagemaker.types.ai_recommendation_target_evaluation

    out: AIRecommendationTargetEvaluationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.ai_recommendation_target_evaluation.deserialize_aws_json_1_1(
                item
            )
        )
    return out
