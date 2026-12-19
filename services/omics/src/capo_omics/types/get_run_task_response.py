"""Generated from Smithy shape ``com.amazonaws.omics#GetRunTaskResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.configuration_details
    import capo_omics.types.image_details
    import capo_omics.types.networking_mode
    import capo_omics.types.s3_uri_for_bucket_or_object
    import capo_omics.types.task_failure_reason
    import capo_omics.types.task_id
    import capo_omics.types.task_instance_type
    import capo_omics.types.task_log_stream
    import capo_omics.types.task_name
    import capo_omics.types.task_status
    import capo_omics.types.task_status_message
    import capo_omics.types.task_timestamp
    import capo_omics.types.task_uuid


class GetRunTaskResponse(TypedDict, closed=True):
    task_id: NotRequired["capo_omics.types.task_id.TaskId"]
    """<p>The task's ID.</p>"""
    status: NotRequired["capo_omics.types.task_status.TaskStatus"]
    """<p>The task's status.</p>"""
    name: NotRequired["capo_omics.types.task_name.TaskName"]
    """<p>The task's name.</p>"""
    cpus: NotRequired["int"]
    """<p>The task's CPU usage.</p>"""
    cache_hit: NotRequired["bool"]
    """<p>Set to true if Amazon Web Services HealthOmics found a matching entry in the run cache for this task.</p>"""
    cache_s3_uri: NotRequired[
        "capo_omics.types.s3_uri_for_bucket_or_object.S3UriForBucketOrObject"
    ]
    """<p>The S3 URI of the cache location.</p>"""
    memory: NotRequired["int"]
    """<p>The task's memory use in gigabytes.</p>"""
    creation_time: NotRequired["capo_omics.types.task_timestamp.TaskTimestamp"]
    """<p>When the task was created.</p>"""
    start_time: NotRequired["capo_omics.types.task_timestamp.TaskTimestamp"]
    """<p>The task's start time.</p>"""
    stop_time: NotRequired["capo_omics.types.task_timestamp.TaskTimestamp"]
    """<p>The task's stop time.</p>"""
    status_message: NotRequired[
        "capo_omics.types.task_status_message.TaskStatusMessage"
    ]
    """<p>The task's status message.</p>"""
    log_stream: NotRequired["capo_omics.types.task_log_stream.TaskLogStream"]
    """<p>The task's log stream.</p>"""
    gpus: NotRequired["int"]
    """<p>The number of Graphics Processing Units (GPU) specified in the task.</p>"""
    instance_type: NotRequired["capo_omics.types.task_instance_type.TaskInstanceType"]
    """<p>The instance type for a task.</p>"""
    failure_reason: NotRequired[
        "capo_omics.types.task_failure_reason.TaskFailureReason"
    ]
    """<p>The reason a task has failed.</p>"""
    image_details: NotRequired["capo_omics.types.image_details.ImageDetails"]
    """<p>Details about the container image that this task uses.</p>"""
    uuid: NotRequired["capo_omics.types.task_uuid.TaskUuid"]
    """<p>The universally unique identifier (UUID) for the workflow task.</p>"""
    networking_mode: NotRequired["capo_omics.types.networking_mode.NetworkingMode"]
    """<p>Configuration for task networking behavior.</p>"""
    configuration: NotRequired[
        "capo_omics.types.configuration_details.ConfigurationDetails"
    ]
    """<p>Configuration details for the task. Present only for tasks of runs that use VPC networking.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetRunTaskResponse) -> dict:
    out: dict = {}
    if "task_id" in value:
        out["taskId"] = value["task_id"]
    if "status" in value:
        out["status"] = value["status"]
    if "name" in value:
        out["name"] = value["name"]
    if "cpus" in value:
        out["cpus"] = value["cpus"]
    if "cache_hit" in value:
        out["cacheHit"] = value["cache_hit"]
    if "cache_s3_uri" in value:
        out["cacheS3Uri"] = value["cache_s3_uri"]
    if "memory" in value:
        out["memory"] = value["memory"]
    if "creation_time" in value:
        import capo_omics.types.task_timestamp

        out["creationTime"] = capo_omics.types.task_timestamp.serialize_json(
            value["creation_time"]
        )
    if "start_time" in value:
        import capo_omics.types.task_timestamp

        out["startTime"] = capo_omics.types.task_timestamp.serialize_json(
            value["start_time"]
        )
    if "stop_time" in value:
        import capo_omics.types.task_timestamp

        out["stopTime"] = capo_omics.types.task_timestamp.serialize_json(
            value["stop_time"]
        )
    if "status_message" in value:
        out["statusMessage"] = value["status_message"]
    if "log_stream" in value:
        out["logStream"] = value["log_stream"]
    if "gpus" in value:
        out["gpus"] = value["gpus"]
    if "instance_type" in value:
        out["instanceType"] = value["instance_type"]
    if "failure_reason" in value:
        out["failureReason"] = value["failure_reason"]
    if "image_details" in value:
        import capo_omics.types.image_details

        out["imageDetails"] = capo_omics.types.image_details.serialize_json(
            value["image_details"]
        )
    if "uuid" in value:
        out["uuid"] = value["uuid"]
    if "networking_mode" in value:
        out["networkingMode"] = value["networking_mode"]
    if "configuration" in value:
        import capo_omics.types.configuration_details

        out["configuration"] = capo_omics.types.configuration_details.serialize_json(
            value["configuration"]
        )
    return out


def deserialize_json(data: dict) -> GetRunTaskResponse:
    out: GetRunTaskResponse = {}  # type: ignore[typeddict-item]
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

        out["creation_time"] = capo_omics.types.task_timestamp.deserialize_json(
            data["creationTime"]
        )
    if data.get("startTime") is not None:
        import capo_omics.types.task_timestamp

        out["start_time"] = capo_omics.types.task_timestamp.deserialize_json(
            data["startTime"]
        )
    if data.get("stopTime") is not None:
        import capo_omics.types.task_timestamp

        out["stop_time"] = capo_omics.types.task_timestamp.deserialize_json(
            data["stopTime"]
        )
    if data.get("statusMessage") is not None:
        out["status_message"] = data["statusMessage"]
    if data.get("logStream") is not None:
        out["log_stream"] = data["logStream"]
    if data.get("gpus") is not None:
        out["gpus"] = data["gpus"]
    if data.get("instanceType") is not None:
        out["instance_type"] = data["instanceType"]
    if data.get("failureReason") is not None:
        out["failure_reason"] = data["failureReason"]
    if data.get("imageDetails") is not None:
        import capo_omics.types.image_details

        out["image_details"] = capo_omics.types.image_details.deserialize_json(
            data["imageDetails"]
        )
    if data.get("uuid") is not None:
        out["uuid"] = data["uuid"]
    if data.get("networkingMode") is not None:
        out["networking_mode"] = data["networkingMode"]
    if data.get("configuration") is not None:
        import capo_omics.types.configuration_details

        out["configuration"] = capo_omics.types.configuration_details.deserialize_json(
            data["configuration"]
        )
    return out
