"""Generated from Smithy shape ``com.amazonaws.ecs#DaemonDeploymentCapacityProvider``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.boxed_integer
    import capo_ecs.types.string


class DaemonDeploymentCapacityProvider(TypedDict, closed=True):
    arn: NotRequired["capo_ecs.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the capacity provider.</p>"""
    running_instance_count: NotRequired["capo_ecs.types.boxed_integer.BoxedInteger"]
    """<p>The number of instances running daemon tasks on this capacity provider.</p>"""
    without_daemon_instance_count: NotRequired[
        "capo_ecs.types.boxed_integer.BoxedInteger"
    ]
    """<p>The number of instances on this capacity provider that are running without the daemon task. This applies to daemons that aren't critical, where the instance remains available for your other tasks even if the daemon task can't start or stops. These instances aren't included in <code>runningInstanceCount</code>.</p>"""
    draining_instance_count: NotRequired["capo_ecs.types.boxed_integer.BoxedInteger"]
    """<p>The number of instances being drained on this capacity provider during the deployment.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DaemonDeploymentCapacityProvider:
    out: DaemonDeploymentCapacityProvider = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("runningInstanceCount") is not None:
        out["running_instance_count"] = data["runningInstanceCount"]
    if data.get("withoutDaemonInstanceCount") is not None:
        out["without_daemon_instance_count"] = data["withoutDaemonInstanceCount"]
    if data.get("drainingInstanceCount") is not None:
        out["draining_instance_count"] = data["drainingInstanceCount"]
    return out
