"""Generated from Smithy shape ``com.amazonaws.ecs#DaemonDeploymentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.daemon_deployment

DaemonDeploymentList: TypeAlias = list[
    "capo_ecs.types.daemon_deployment.DaemonDeployment"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DaemonDeploymentList:
    import capo_ecs.types.daemon_deployment

    out: DaemonDeploymentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ecs.types.daemon_deployment._deserialize_aws_json_1_1(item))
    return out
