"""Generated from Smithy shape ``com.amazonaws.ecs#DaemonDeploymentSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.daemon_deployment_summary

DaemonDeploymentSummaryList: TypeAlias = list[
    "capo_ecs.types.daemon_deployment_summary.DaemonDeploymentSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DaemonDeploymentSummaryList:
    import capo_ecs.types.daemon_deployment_summary

    out: DaemonDeploymentSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ecs.types.daemon_deployment_summary._deserialize_aws_json_1_1(item)
        )
    return out
