"""Generated from Smithy shape ``com.amazonaws.batch#AttemptContainerDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.integer
    import capo_batch.types.network_interface_list
    import capo_batch.types.string


class AttemptContainerDetail(TypedDict, closed=True):
    container_instance_arn: NotRequired["capo_batch.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the Amazon ECS container instance that hosts the job attempt.</p>"""
    task_arn: NotRequired["capo_batch.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the Amazon ECS task that's associated with the job attempt. Each container attempt receives a task ARN when they reach the <code>STARTING</code> status.</p>"""
    exit_code: NotRequired["capo_batch.types.integer.Integer"]
    """<p>The exit code for the job attempt. A non-zero exit code is considered failed.</p>"""
    reason: NotRequired["capo_batch.types.string.String"]
    """<p>A short (255 max characters) human-readable string to provide additional details for a running or stopped container.</p>"""
    log_stream_name: NotRequired["capo_batch.types.string.String"]
    """<p>The name of the CloudWatch Logs log stream that's associated with the container. The log group for Batch jobs is <code>/aws/batch/job</code>. Each container attempt receives a log stream name when they reach the <code>RUNNING</code> status.</p>"""
    network_interfaces: NotRequired[
        "capo_batch.types.network_interface_list.NetworkInterfaceList"
    ]
    """<p>The network interfaces that are associated with the job attempt.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AttemptContainerDetail:
    out: AttemptContainerDetail = {}  # type: ignore[typeddict-item]
    if data.get("containerInstanceArn") is not None:
        out["container_instance_arn"] = data["containerInstanceArn"]
    if data.get("taskArn") is not None:
        out["task_arn"] = data["taskArn"]
    if data.get("exitCode") is not None:
        out["exit_code"] = data["exitCode"]
    if data.get("reason") is not None:
        out["reason"] = data["reason"]
    if data.get("logStreamName") is not None:
        out["log_stream_name"] = data["logStreamName"]
    if data.get("networkInterfaces") is not None:
        import capo_batch.types.network_interface_list

        out["network_interfaces"] = (
            capo_batch.types.network_interface_list._deserialize_json(
                data["networkInterfaces"]
            )
        )
    return out
