"""Generated from Smithy shape ``com.amazonaws.autoscalingplans#ScalingPolicies``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_auto_scaling_plans.types.scaling_policy

ScalingPolicies: TypeAlias = list[
    "capo_auto_scaling_plans.types.scaling_policy.ScalingPolicy"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ScalingPolicies:
    import capo_auto_scaling_plans.types.scaling_policy

    out: ScalingPolicies = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_auto_scaling_plans.types.scaling_policy._deserialize_aws_json_1_1(item)
        )
    return out
