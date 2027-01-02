"""Generated from Smithy shape ``com.amazonaws.ecs#DaemonDeploymentRevisionDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.boxed_integer
    import capo_ecs.types.daemon_deployment_capacity_provider_list
    import capo_ecs.types.string


class DaemonDeploymentRevisionDetail(TypedDict, closed=True):
    arn: NotRequired["capo_ecs.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the daemon revision.</p>"""
    capacity_providers: NotRequired[
        "capo_ecs.types.daemon_deployment_capacity_provider_list.DaemonDeploymentCapacityProviderList"
    ]
    """<p>The capacity providers associated with this daemon revision during the deployment.</p>"""
    total_running_instance_count: NotRequired[
        "capo_ecs.types.boxed_integer.BoxedInteger"
    ]
    """<p>The total number of instances running daemon tasks for this revision.</p>"""
    total_without_daemon_instance_count: NotRequired[
        "capo_ecs.types.boxed_integer.BoxedInteger"
    ]
    """<p>The total number of instances running without the daemon task for this revision, across all capacity providers. These instances aren't included in <code>totalRunningInstanceCount</code>.</p>"""
    total_draining_instance_count: NotRequired[
        "capo_ecs.types.boxed_integer.BoxedInteger"
    ]
    """<p>The total number of instances being drained for this revision during the deployment.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DaemonDeploymentRevisionDetail:
    out: DaemonDeploymentRevisionDetail = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("capacityProviders") is not None:
        import capo_ecs.types.daemon_deployment_capacity_provider_list

        out["capacity_providers"] = (
            capo_ecs.types.daemon_deployment_capacity_provider_list._deserialize_aws_json_1_1(
                data["capacityProviders"]
            )
        )
    if data.get("totalRunningInstanceCount") is not None:
        out["total_running_instance_count"] = data["totalRunningInstanceCount"]
    if data.get("totalWithoutDaemonInstanceCount") is not None:
        out["total_without_daemon_instance_count"] = data[
            "totalWithoutDaemonInstanceCount"
        ]
    if data.get("totalDrainingInstanceCount") is not None:
        out["total_draining_instance_count"] = data["totalDrainingInstanceCount"]
    return out
