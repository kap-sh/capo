"""Generated from Smithy shape ``com.amazonaws.sagemaker#ExpectedPerformanceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_recommendation_performance_metric

ExpectedPerformanceList: TypeAlias = list[
    "capo_sagemaker.types.ai_recommendation_performance_metric.AIRecommendationPerformanceMetric"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ExpectedPerformanceList:
    import capo_sagemaker.types.ai_recommendation_performance_metric

    out: ExpectedPerformanceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.ai_recommendation_performance_metric._deserialize_aws_json_1_1(
                item
            )
        )
    return out
