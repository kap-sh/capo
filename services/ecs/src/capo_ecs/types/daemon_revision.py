"""Generated from Smithy shape ``com.amazonaws.ecs#DaemonRevision``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.boxed_boolean
    import capo_ecs.types.daemon_container_images
    import capo_ecs.types.daemon_propagate_tags
    import capo_ecs.types.string
    import capo_ecs.types.timestamp


class DaemonRevision(TypedDict, closed=True):
    daemon_revision_arn: NotRequired["capo_ecs.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the daemon revision.</p>"""
    cluster_arn: NotRequired["capo_ecs.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the cluster that hosts the daemon.</p>"""
    daemon_arn: NotRequired["capo_ecs.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the daemon for this revision.</p>"""
    daemon_task_definition_arn: NotRequired["capo_ecs.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the daemon task definition used by this revision.</p>"""
    created_at: NotRequired["capo_ecs.types.timestamp.Timestamp"]
    """<p>The Unix timestamp for the time when the daemon revision was created.</p>"""
    container_images: NotRequired[
        "capo_ecs.types.daemon_container_images.DaemonContainerImages"
    ]
    """<p>The container images used by the daemon revision.</p>"""
    propagate_tags: NotRequired[
        "capo_ecs.types.daemon_propagate_tags.DaemonPropagateTags"
    ]
    """<p>Specifies whether tags are propagated from the daemon to the daemon tasks.</p>"""
    enable_ecs_managed_tags: NotRequired["capo_ecs.types.boxed_boolean.BoxedBoolean"]
    """<p>Specifies whether Amazon ECS managed tags are turned on for the daemon tasks.</p>"""
    enable_execute_command: NotRequired["capo_ecs.types.boxed_boolean.BoxedBoolean"]
    """<p>Specifies whether the execute command functionality is turned on for the daemon tasks.</p>"""
    critical: NotRequired["capo_ecs.types.boxed_boolean.BoxedBoolean"]
    """<p>If the <code>critical</code> parameter of this daemon revision is <code>true</code>, and the daemon task fails, stops, or becomes unhealthy, Amazon ECS drains the container instance and stops the other tasks running on it. If the parameter is <code>false</code>, the daemon task failure doesn't affect the other tasks on the instance, and doesn't block instance registration. The default value is <code>true</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DaemonRevision:
    out: DaemonRevision = {}  # type: ignore[typeddict-item]
    if data.get("daemonRevisionArn") is not None:
        out["daemon_revision_arn"] = data["daemonRevisionArn"]
    if data.get("clusterArn") is not None:
        out["cluster_arn"] = data["clusterArn"]
    if data.get("daemonArn") is not None:
        out["daemon_arn"] = data["daemonArn"]
    if data.get("daemonTaskDefinitionArn") is not None:
        out["daemon_task_definition_arn"] = data["daemonTaskDefinitionArn"]
    if data.get("createdAt") is not None:
        import capo_ecs.types.timestamp

        out["created_at"] = capo_ecs.types.timestamp._deserialize_aws_json_1_1(
            data["createdAt"]
        )
    if data.get("containerImages") is not None:
        import capo_ecs.types.daemon_container_images

        out["container_images"] = (
            capo_ecs.types.daemon_container_images._deserialize_aws_json_1_1(
                data["containerImages"]
            )
        )
    if data.get("propagateTags") is not None:
        import capo_ecs.types.daemon_propagate_tags

        out["propagate_tags"] = (
            capo_ecs.types.daemon_propagate_tags._deserialize_aws_json_1_1(
                data["propagateTags"]
            )
        )
    if data.get("enableECSManagedTags") is not None:
        out["enable_ecs_managed_tags"] = data["enableECSManagedTags"]
    if data.get("enableExecuteCommand") is not None:
        out["enable_execute_command"] = data["enableExecuteCommand"]
    if data.get("critical") is not None:
        out["critical"] = data["critical"]
    return out
