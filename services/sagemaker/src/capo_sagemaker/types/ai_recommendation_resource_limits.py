"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIRecommendationResourceLimits``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_recommendation_accelerator_limit_list


class AIRecommendationResourceLimits(TypedDict, closed=True):
    accelerator_limits: NotRequired[
        "capo_sagemaker.types.ai_recommendation_accelerator_limit_list.AIRecommendationAcceleratorLimitList"
    ]
    """<p>The most accelerator devices a recommended deployment may use, per instance type. Each instance type may appear at most once and, when <code>InstanceTypes</code> is set, must be one of them. On a cluster job it must be the instance type <code>ClusterConfig.ComputeAllowance.NodeLimits</code> selects. An instance type with no entry has no limit. Absent means no limit.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AIRecommendationResourceLimits) -> dict:
    out: dict = {}
    if "accelerator_limits" in value:
        import capo_sagemaker.types.ai_recommendation_accelerator_limit_list

        out["AcceleratorLimits"] = (
            capo_sagemaker.types.ai_recommendation_accelerator_limit_list._serialize_aws_json_1_1(
                value["accelerator_limits"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> AIRecommendationResourceLimits:
    out: AIRecommendationResourceLimits = {}  # type: ignore[typeddict-item]
    if data.get("AcceleratorLimits") is not None:
        import capo_sagemaker.types.ai_recommendation_accelerator_limit_list

        out["accelerator_limits"] = (
            capo_sagemaker.types.ai_recommendation_accelerator_limit_list._deserialize_aws_json_1_1(
                data["AcceleratorLimits"]
            )
        )
    return out
