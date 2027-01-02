"""Generated from Smithy shape ``com.amazonaws.braket#GetQuantumTaskResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_braket.types.action_metadata
    import capo_braket.types.associations
    import capo_braket.types.device_arn
    import capo_braket.types.experimental_capabilities
    import capo_braket.types.job_arn
    import capo_braket.types.json_value
    import capo_braket.types.quantum_task_arn
    import capo_braket.types.quantum_task_queue_info
    import capo_braket.types.quantum_task_status
    import capo_braket.types.tags_map


class GetQuantumTaskResponse(TypedDict, closed=True):
    quantum_task_arn: "capo_braket.types.quantum_task_arn.QuantumTaskArn"
    """<p>The ARN of the quantum task.</p>"""
    status: "capo_braket.types.quantum_task_status.QuantumTaskStatus"
    """<p>The status of the quantum task.</p>"""
    failure_reason: NotRequired["str"]
    """<p>The reason that a quantum task failed.</p>"""
    device_arn: "capo_braket.types.device_arn.DeviceArn"
    """<p>The ARN of the device the quantum task was run on.</p>"""
    device_parameters: "capo_braket.types.json_value.JsonValue"
    """<p>The parameters for the device on which the quantum task ran.</p>"""
    shots: "int"
    """<p>The number of shots used in the quantum task.</p>"""
    output_s3_bucket: "str"
    """<p>The S3 bucket where quantum task results are stored.</p>"""
    output_s3_directory: "str"
    """<p>The folder in the S3 bucket where quantum task results are stored.</p>"""
    created_at: "datetime.datetime"
    """<p>The time at which the quantum task was created.</p>"""
    ended_at: NotRequired["datetime.datetime"]
    """<p>The time at which the quantum task ended.</p>"""
    tags: NotRequired["capo_braket.types.tags_map.TagsMap"]
    """<p>The tags that belong to this quantum task.</p>"""
    job_arn: NotRequired["capo_braket.types.job_arn.JobArn"]
    """<p>The ARN of the Amazon Braket job associated with the quantum task.</p>"""
    queue_info: NotRequired[
        "capo_braket.types.quantum_task_queue_info.QuantumTaskQueueInfo"
    ]
    """<p>Queue information for the requested quantum task. Only returned if <code>QueueInfo</code> is specified in the <code>additionalAttributeNames"</code> field in the <code>GetQuantumTask</code> API request.</p>"""
    associations: NotRequired["capo_braket.types.associations.Associations"]
    """<p>The list of Amazon Braket resources associated with the quantum task.</p>"""
    num_successful_shots: NotRequired["int"]
    """<p>The number of successful shots for the quantum task. This is available after a successfully completed quantum task.</p>"""
    action_metadata: NotRequired["capo_braket.types.action_metadata.ActionMetadata"]
    """<p>Metadata about the action performed by the quantum task, including information about the type of action and program counts.</p>"""
    experimental_capabilities: NotRequired[
        "capo_braket.types.experimental_capabilities.ExperimentalCapabilities"
    ]
    """<p>Enabled experimental capabilities for the quantum task, if any.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetQuantumTaskResponse:
    out: GetQuantumTaskResponse = {}  # type: ignore[typeddict-item]
    if data.get("quantumTaskArn") is not None:
        out["quantum_task_arn"] = data["quantumTaskArn"]
    else:
        out["quantum_task_arn"] = ""
    if data.get("status") is not None:
        out["status"] = data["status"]
    else:
        out["status"] = ""
    if data.get("failureReason") is not None:
        out["failure_reason"] = data["failureReason"]
    if data.get("deviceArn") is not None:
        out["device_arn"] = data["deviceArn"]
    else:
        out["device_arn"] = ""
    if data.get("deviceParameters") is not None:
        out["device_parameters"] = data["deviceParameters"]
    else:
        out["device_parameters"] = ""
    if data.get("shots") is not None:
        out["shots"] = data["shots"]
    else:
        out["shots"] = 0
    if data.get("outputS3Bucket") is not None:
        out["output_s3_bucket"] = data["outputS3Bucket"]
    else:
        out["output_s3_bucket"] = ""
    if data.get("outputS3Directory") is not None:
        out["output_s3_directory"] = data["outputS3Directory"]
    else:
        out["output_s3_directory"] = ""
    if data.get("createdAt") is not None:
        import datetime

        out["created_at"] = datetime.datetime.fromisoformat(
            data["createdAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("endedAt") is not None:
        import datetime

        out["ended_at"] = datetime.datetime.fromisoformat(
            data["endedAt"].replace("Z", "+00:00")
        )
    if data.get("tags") is not None:
        import capo_braket.types.tags_map

        out["tags"] = capo_braket.types.tags_map._deserialize_json(data["tags"])
    if data.get("jobArn") is not None:
        out["job_arn"] = data["jobArn"]
    if data.get("queueInfo") is not None:
        import capo_braket.types.quantum_task_queue_info

        out["queue_info"] = capo_braket.types.quantum_task_queue_info._deserialize_json(
            data["queueInfo"]
        )
    if data.get("associations") is not None:
        import capo_braket.types.associations

        out["associations"] = capo_braket.types.associations._deserialize_json(
            data["associations"]
        )
    if data.get("numSuccessfulShots") is not None:
        out["num_successful_shots"] = data["numSuccessfulShots"]
    if data.get("actionMetadata") is not None:
        import capo_braket.types.action_metadata

        out["action_metadata"] = capo_braket.types.action_metadata._deserialize_json(
            data["actionMetadata"]
        )
    if data.get("experimentalCapabilities") is not None:
        import capo_braket.types.experimental_capabilities

        out["experimental_capabilities"] = (
            capo_braket.types.experimental_capabilities._deserialize_json(
                data["experimentalCapabilities"]
            )
        )
    return out
