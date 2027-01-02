"""Generated from Smithy shape ``com.amazonaws.ecs#DaemonDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.daemon_revision_detail_list
    import capo_ecs.types.daemon_status
    import capo_ecs.types.string
    import capo_ecs.types.timestamp


class DaemonDetail(TypedDict, closed=True):
    daemon_arn: NotRequired["capo_ecs.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the daemon.</p>"""
    cluster_arn: NotRequired["capo_ecs.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the cluster that the daemon is running in.</p>"""
    status: NotRequired["capo_ecs.types.daemon_status.DaemonStatus"]
    """<p>The status of the daemon.</p>"""
    current_revisions: NotRequired[
        "capo_ecs.types.daemon_revision_detail_list.DaemonRevisionDetailList"
    ]
    """<p>The current daemon revision details, including the running task counts per capacity provider.</p>"""
    deployment_arn: NotRequired["capo_ecs.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the most recent daemon deployment.</p>"""
    created_at: NotRequired["capo_ecs.types.timestamp.Timestamp"]
    """<p>The Unix timestamp for the time when the daemon was created.</p>"""
    updated_at: NotRequired["capo_ecs.types.timestamp.Timestamp"]
    """<p>The Unix timestamp for the time when the daemon was last updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DaemonDetail:
    out: DaemonDetail = {}  # type: ignore[typeddict-item]
    if data.get("daemonArn") is not None:
        out["daemon_arn"] = data["daemonArn"]
    if data.get("clusterArn") is not None:
        out["cluster_arn"] = data["clusterArn"]
    if data.get("status") is not None:
        import capo_ecs.types.daemon_status

        out["status"] = capo_ecs.types.daemon_status._deserialize_aws_json_1_1(
            data["status"]
        )
    if data.get("currentRevisions") is not None:
        import capo_ecs.types.daemon_revision_detail_list

        out["current_revisions"] = (
            capo_ecs.types.daemon_revision_detail_list._deserialize_aws_json_1_1(
                data["currentRevisions"]
            )
        )
    if data.get("deploymentArn") is not None:
        out["deployment_arn"] = data["deploymentArn"]
    if data.get("createdAt") is not None:
        import capo_ecs.types.timestamp

        out["created_at"] = capo_ecs.types.timestamp._deserialize_aws_json_1_1(
            data["createdAt"]
        )
    if data.get("updatedAt") is not None:
        import capo_ecs.types.timestamp

        out["updated_at"] = capo_ecs.types.timestamp._deserialize_aws_json_1_1(
            data["updatedAt"]
        )
    return out
