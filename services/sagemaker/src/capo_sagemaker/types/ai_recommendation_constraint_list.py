"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIRecommendationConstraintList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_recommendation_constraint

AIRecommendationConstraintList: TypeAlias = list[
    "capo_sagemaker.types.ai_recommendation_constraint.AIRecommendationConstraint"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AIRecommendationConstraintList) -> list:
    import capo_sagemaker.types.ai_recommendation_constraint

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.ai_recommendation_constraint._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> AIRecommendationConstraintList:
    import capo_sagemaker.types.ai_recommendation_constraint

    out: AIRecommendationConstraintList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.ai_recommendation_constraint._deserialize_aws_json_1_1(
                item
            )
        )
    return out
