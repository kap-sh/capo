"""Generated from Smithy shape ``com.amazonaws.ecs#DaemonDeploymentCapacityProviderList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.daemon_deployment_capacity_provider

DaemonDeploymentCapacityProviderList: TypeAlias = list[
    "capo_ecs.types.daemon_deployment_capacity_provider.DaemonDeploymentCapacityProvider"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DaemonDeploymentCapacityProviderList:
    import capo_ecs.types.daemon_deployment_capacity_provider

    out: DaemonDeploymentCapacityProviderList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ecs.types.daemon_deployment_capacity_provider._deserialize_aws_json_1_1(
                item
            )
        )
    return out
