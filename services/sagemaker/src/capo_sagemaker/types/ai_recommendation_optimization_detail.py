"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIRecommendationOptimizationDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_recommendation_optimization_config_map
    import capo_sagemaker.types.ai_recommendation_optimization_type


class AIRecommendationOptimizationDetail(TypedDict, closed=True):
    optimization_type: NotRequired[
        "capo_sagemaker.types.ai_recommendation_optimization_type.AIRecommendationOptimizationType"
    ]
    """<p>The type of optimization. Valid values are <code>SpeculativeDecoding</code> and <code>KernelTuning</code>.</p>"""
    optimization_config: NotRequired[
        "capo_sagemaker.types.ai_recommendation_optimization_config_map.AIRecommendationOptimizationConfigMap"
    ]
    """<p>A map of configuration parameters for the optimization technique.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AIRecommendationOptimizationDetail:
    out: AIRecommendationOptimizationDetail = {}  # type: ignore[typeddict-item]
    if data.get("OptimizationType") is not None:
        import capo_sagemaker.types.ai_recommendation_optimization_type

        out["optimization_type"] = (
            capo_sagemaker.types.ai_recommendation_optimization_type._deserialize_aws_json_1_1(
                data["OptimizationType"]
            )
        )
    if data.get("OptimizationConfig") is not None:
        import capo_sagemaker.types.ai_recommendation_optimization_config_map

        out["optimization_config"] = (
            capo_sagemaker.types.ai_recommendation_optimization_config_map._deserialize_aws_json_1_1(
                data["OptimizationConfig"]
            )
        )
    return out
