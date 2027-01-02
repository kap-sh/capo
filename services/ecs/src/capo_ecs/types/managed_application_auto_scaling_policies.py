"""Generated from Smithy shape ``com.amazonaws.ecs#ManagedApplicationAutoScalingPolicies``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.managed_application_auto_scaling_policy

ManagedApplicationAutoScalingPolicies: TypeAlias = list[
    "capo_ecs.types.managed_application_auto_scaling_policy.ManagedApplicationAutoScalingPolicy"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ManagedApplicationAutoScalingPolicies:
    import capo_ecs.types.managed_application_auto_scaling_policy

    out: ManagedApplicationAutoScalingPolicies = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ecs.types.managed_application_auto_scaling_policy._deserialize_aws_json_1_1(
                item
            )
        )
    return out
