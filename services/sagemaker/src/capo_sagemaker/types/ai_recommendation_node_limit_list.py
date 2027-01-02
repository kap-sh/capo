"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIRecommendationNodeLimitList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_recommendation_node_limit

AIRecommendationNodeLimitList: TypeAlias = list[
    "capo_sagemaker.types.ai_recommendation_node_limit.AIRecommendationNodeLimit"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AIRecommendationNodeLimitList) -> list:
    import capo_sagemaker.types.ai_recommendation_node_limit

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.ai_recommendation_node_limit._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> AIRecommendationNodeLimitList:
    import capo_sagemaker.types.ai_recommendation_node_limit

    out: AIRecommendationNodeLimitList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.ai_recommendation_node_limit._deserialize_aws_json_1_1(
                item
            )
        )
    return out
