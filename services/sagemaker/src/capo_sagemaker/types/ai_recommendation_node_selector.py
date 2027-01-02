"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIRecommendationNodeSelector``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_recommendation_instance_type


class AIRecommendationNodeSelector(TypedDict, closed=True):
    instance_type: NotRequired[
        "capo_sagemaker.types.ai_recommendation_instance_type.AIRecommendationInstanceType"
    ]
    """<p>The instance type the selection applies to.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AIRecommendationNodeSelector) -> dict:
    out: dict = {}
    if "instance_type" in value:
        import capo_sagemaker.types.ai_recommendation_instance_type

        out["InstanceType"] = (
            capo_sagemaker.types.ai_recommendation_instance_type._serialize_aws_json_1_1(
                value["instance_type"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> AIRecommendationNodeSelector:
    out: AIRecommendationNodeSelector = {}  # type: ignore[typeddict-item]
    if data.get("InstanceType") is not None:
        import capo_sagemaker.types.ai_recommendation_instance_type

        out["instance_type"] = (
            capo_sagemaker.types.ai_recommendation_instance_type._deserialize_aws_json_1_1(
                data["InstanceType"]
            )
        )
    return out
