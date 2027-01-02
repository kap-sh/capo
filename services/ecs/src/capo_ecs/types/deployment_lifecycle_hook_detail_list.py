"""Generated from Smithy shape ``com.amazonaws.ecs#DeploymentLifecycleHookDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.deployment_lifecycle_hook_detail

DeploymentLifecycleHookDetailList: TypeAlias = list[
    "capo_ecs.types.deployment_lifecycle_hook_detail.DeploymentLifecycleHookDetail"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DeploymentLifecycleHookDetailList:
    import capo_ecs.types.deployment_lifecycle_hook_detail

    out: DeploymentLifecycleHookDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ecs.types.deployment_lifecycle_hook_detail._deserialize_aws_json_1_1(
                item
            )
        )
    return out
