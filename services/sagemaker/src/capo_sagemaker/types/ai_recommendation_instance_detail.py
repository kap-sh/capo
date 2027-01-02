"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIRecommendationInstanceDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_recommendation_copy_count_per_instance
    import capo_sagemaker.types.ai_recommendation_instance_count
    import capo_sagemaker.types.ai_recommendation_instance_type


class AIRecommendationInstanceDetail(TypedDict, closed=True):
    instance_type: NotRequired[
        "capo_sagemaker.types.ai_recommendation_instance_type.AIRecommendationInstanceType"
    ]
    """<p>The recommended instance type.</p>"""
    instance_count: NotRequired[
        "capo_sagemaker.types.ai_recommendation_instance_count.AIRecommendationInstanceCount"
    ]
    """<p>The recommended number of instances.</p>"""
    copy_count_per_instance: NotRequired[
        "capo_sagemaker.types.ai_recommendation_copy_count_per_instance.AIRecommendationCopyCountPerInstance"
    ]
    """<p>The number of model copies per instance.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AIRecommendationInstanceDetail:
    out: AIRecommendationInstanceDetail = {}  # type: ignore[typeddict-item]
    if data.get("InstanceType") is not None:
        import capo_sagemaker.types.ai_recommendation_instance_type

        out["instance_type"] = (
            capo_sagemaker.types.ai_recommendation_instance_type._deserialize_aws_json_1_1(
                data["InstanceType"]
            )
        )
    if data.get("InstanceCount") is not None:
        out["instance_count"] = data["InstanceCount"]
    if data.get("CopyCountPerInstance") is not None:
        out["copy_count_per_instance"] = data["CopyCountPerInstance"]
    return out
