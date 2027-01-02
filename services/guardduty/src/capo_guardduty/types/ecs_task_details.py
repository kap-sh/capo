"""Generated from Smithy shape ``com.amazonaws.guardduty#EcsTaskDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.containers
    import capo_guardduty.types.string
    import capo_guardduty.types.tags
    import capo_guardduty.types.timestamp
    import capo_guardduty.types.volumes


class EcsTaskDetails(TypedDict, closed=True):
    arn: NotRequired["capo_guardduty.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the task.</p>"""
    definition_arn: NotRequired["capo_guardduty.types.string.String"]
    """<p>The ARN of the task definition that creates the task.</p>"""
    version: NotRequired["capo_guardduty.types.string.String"]
    """<p>The version counter for the task.</p>"""
    task_created_at: NotRequired["capo_guardduty.types.timestamp.Timestamp"]
    """<p>The Unix timestamp for the time when the task was created.</p>"""
    started_at: NotRequired["capo_guardduty.types.timestamp.Timestamp"]
    """<p>The Unix timestamp for the time when the task started.</p>"""
    started_by: NotRequired["capo_guardduty.types.string.String"]
    """<p>Contains the tag specified when a task is started.</p>"""
    tags: NotRequired["capo_guardduty.types.tags.Tags"]
    """<p>The tags of the ECS Task.</p>"""
    volumes: NotRequired["capo_guardduty.types.volumes.Volumes"]
    """<p>The list of data volume definitions for the task.</p>"""
    containers: NotRequired["capo_guardduty.types.containers.Containers"]
    """<p>The containers that's associated with the task.</p>"""
    group: NotRequired["capo_guardduty.types.string.String"]
    """<p>The name of the task group that's associated with the task.</p>"""
    launch_type: NotRequired["capo_guardduty.types.string.String"]
    """<p>A capacity on which the task is running. For example, <code>Fargate</code> and <code>EC2</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EcsTaskDetails:
    out: EcsTaskDetails = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("definitionArn") is not None:
        out["definition_arn"] = data["definitionArn"]
    if data.get("version") is not None:
        out["version"] = data["version"]
    if data.get("createdAt") is not None:
        import capo_guardduty.types.timestamp

        out["task_created_at"] = capo_guardduty.types.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("startedAt") is not None:
        import capo_guardduty.types.timestamp

        out["started_at"] = capo_guardduty.types.timestamp._deserialize_json(
            data["startedAt"]
        )
    if data.get("startedBy") is not None:
        out["started_by"] = data["startedBy"]
    if data.get("tags") is not None:
        import capo_guardduty.types.tags

        out["tags"] = capo_guardduty.types.tags._deserialize_json(data["tags"])
    if data.get("volumes") is not None:
        import capo_guardduty.types.volumes

        out["volumes"] = capo_guardduty.types.volumes._deserialize_json(data["volumes"])
    if data.get("containers") is not None:
        import capo_guardduty.types.containers

        out["containers"] = capo_guardduty.types.containers._deserialize_json(
            data["containers"]
        )
    if data.get("group") is not None:
        out["group"] = data["group"]
    if data.get("launchType") is not None:
        out["launch_type"] = data["launchType"]
    return out
