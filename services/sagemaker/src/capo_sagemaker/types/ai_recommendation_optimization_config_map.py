"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIRecommendationOptimizationConfigMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.string

AIRecommendationOptimizationConfigMap: TypeAlias = dict[
    "capo_sagemaker.types.string.String", "capo_sagemaker.types.string.String"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AIRecommendationOptimizationConfigMap:
    out: AIRecommendationOptimizationConfigMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
