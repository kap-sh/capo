"""Generated from Smithy shape ``com.amazonaws.sagemaker#DynamicScalingConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.integer
    import capo_sagemaker.types.scaling_policies


class DynamicScalingConfiguration(TypedDict, closed=True):
    min_capacity: NotRequired["capo_sagemaker.types.integer.Integer"]
    """<p>The recommended minimum capacity to specify for your autoscaling policy.</p>"""
    max_capacity: NotRequired["capo_sagemaker.types.integer.Integer"]
    """<p>The recommended maximum capacity to specify for your autoscaling policy.</p>"""
    scale_in_cooldown: NotRequired["capo_sagemaker.types.integer.Integer"]
    """<p>The recommended scale in cooldown time for your autoscaling policy.</p>"""
    scale_out_cooldown: NotRequired["capo_sagemaker.types.integer.Integer"]
    """<p>The recommended scale out cooldown time for your autoscaling policy.</p>"""
    scaling_policies: NotRequired[
        "capo_sagemaker.types.scaling_policies.ScalingPolicies"
    ]
    """<p>An object of the scaling policies for each metric.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DynamicScalingConfiguration:
    out: DynamicScalingConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("MinCapacity") is not None:
        out["min_capacity"] = data["MinCapacity"]
    if data.get("MaxCapacity") is not None:
        out["max_capacity"] = data["MaxCapacity"]
    if data.get("ScaleInCooldown") is not None:
        out["scale_in_cooldown"] = data["ScaleInCooldown"]
    if data.get("ScaleOutCooldown") is not None:
        out["scale_out_cooldown"] = data["ScaleOutCooldown"]
    if data.get("ScalingPolicies") is not None:
        import capo_sagemaker.types.scaling_policies

        out["scaling_policies"] = (
            capo_sagemaker.types.scaling_policies._deserialize_aws_json_1_1(
                data["ScalingPolicies"]
            )
        )
    return out
