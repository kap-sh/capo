"""Generated from Smithy shape ``com.amazonaws.omics#TaskListItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.s3_uri_for_bucket_or_object
    import capo_omics.types.task_id
    import capo_omics.types.task_instance_type
    import capo_omics.types.task_name
    import capo_omics.types.task_status
    import capo_omics.types.task_timestamp
    import capo_omics.types.task_uuid


class TaskListItem(TypedDict, closed=True):
    task_id: NotRequired["capo_omics.types.task_id.TaskId"]
    """<p>The task's ID.</p>"""
    status: NotRequired["capo_omics.types.task_status.TaskStatus"]
    """<p>The task's status.</p>"""
    name: NotRequired["capo_omics.types.task_name.TaskName"]
    """<p>The task's name.</p>"""
    cpus: NotRequired["int"]
    """<p>The task's CPU count.</p>"""
    cache_hit: NotRequired["bool"]
    """<p>Set to true if Amazon Web Services HealthOmics found a matching entry in the run cache for this task.</p>"""
    cache_s3_uri: NotRequired[
        "capo_omics.types.s3_uri_for_bucket_or_object.S3UriForBucketOrObject"
    ]
    """<p>The S3 URI of the cache location.</p>"""
    memory: NotRequired["int"]
    """<p>The task's memory use in gigabyes.</p>"""
    creation_time: NotRequired["capo_omics.types.task_timestamp.TaskTimestamp"]
    """<p>When the task was created.</p>"""
    start_time: NotRequired["capo_omics.types.task_timestamp.TaskTimestamp"]
    """<p>When the task started.</p>"""
    stop_time: NotRequired["capo_omics.types.task_timestamp.TaskTimestamp"]
    """<p>When the task stopped.</p>"""
    gpus: NotRequired["int"]
    """<p> The number of Graphics Processing Units (GPU) specified for the task. </p>"""
    instance_type: NotRequired["capo_omics.types.task_instance_type.TaskInstanceType"]
    """<p> The instance type for a task.</p>"""
    uuid: NotRequired["capo_omics.types.task_uuid.TaskUuid"]
    """<p>The universally unique identifier (UUID) for the workflow task.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TaskListItem:
    out: TaskListItem = {}  # type: ignore[typeddict-item]
    if data.get("taskId") is not None:
        out["task_id"] = data["taskId"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("cpus") is not None:
        out["cpus"] = data["cpus"]
    if data.get("cacheHit") is not None:
        out["cache_hit"] = data["cacheHit"]
    if data.get("cacheS3Uri") is not None:
        out["cache_s3_uri"] = data["cacheS3Uri"]
    if data.get("memory") is not None:
        out["memory"] = data["memory"]
    if data.get("creationTime") is not None:
        import capo_omics.types.task_timestamp

        out["creation_time"] = capo_omics.types.task_timestamp._deserialize_json(
            data["creationTime"]
        )
    if data.get("startTime") is not None:
        import capo_omics.types.task_timestamp

        out["start_time"] = capo_omics.types.task_timestamp._deserialize_json(
            data["startTime"]
        )
    if data.get("stopTime") is not None:
        import capo_omics.types.task_timestamp

        out["stop_time"] = capo_omics.types.task_timestamp._deserialize_json(
            data["stopTime"]
        )
    if data.get("gpus") is not None:
        out["gpus"] = data["gpus"]
    if data.get("instanceType") is not None:
        out["instance_type"] = data["instanceType"]
    if data.get("uuid") is not None:
        out["uuid"] = data["uuid"]
    return out
