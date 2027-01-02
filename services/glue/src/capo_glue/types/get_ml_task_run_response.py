"""Generated from Smithy shape ``com.amazonaws.glue#GetMLTaskRunResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.execution_time
    import capo_glue.types.generic_string
    import capo_glue.types.hash_string
    import capo_glue.types.task_run_properties
    import capo_glue.types.task_status_type
    import capo_glue.types.timestamp


class GetMLTaskRunResponse(TypedDict, closed=True):
    transform_id: NotRequired["capo_glue.types.hash_string.HashString"]
    """<p>The unique identifier of the task run.</p>"""
    task_run_id: NotRequired["capo_glue.types.hash_string.HashString"]
    """<p>The unique run identifier associated with this run.</p>"""
    status: NotRequired["capo_glue.types.task_status_type.TaskStatusType"]
    """<p>The status for this task run.</p>"""
    log_group_name: NotRequired["capo_glue.types.generic_string.GenericString"]
    """<p>The names of the log groups that are associated with the task run.</p>"""
    properties: NotRequired["capo_glue.types.task_run_properties.TaskRunProperties"]
    """<p>The list of properties that are associated with the task run.</p>"""
    error_string: NotRequired["capo_glue.types.generic_string.GenericString"]
    """<p>The error strings that are associated with the task run.</p>"""
    started_on: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>The date and time when this task run started.</p>"""
    last_modified_on: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>The date and time when this task run was last modified.</p>"""
    completed_on: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>The date and time when this task run was completed.</p>"""
    execution_time: "capo_glue.types.execution_time.ExecutionTime"
    """<p>The amount of time (in seconds) that the task run consumed resources.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetMLTaskRunResponse:
    out: GetMLTaskRunResponse = {}  # type: ignore[typeddict-item]
    if data.get("TransformId") is not None:
        out["transform_id"] = data["TransformId"]
    if data.get("TaskRunId") is not None:
        out["task_run_id"] = data["TaskRunId"]
    if data.get("Status") is not None:
        import capo_glue.types.task_status_type

        out["status"] = capo_glue.types.task_status_type._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("LogGroupName") is not None:
        out["log_group_name"] = data["LogGroupName"]
    if data.get("Properties") is not None:
        import capo_glue.types.task_run_properties

        out["properties"] = (
            capo_glue.types.task_run_properties._deserialize_aws_json_1_1(
                data["Properties"]
            )
        )
    if data.get("ErrorString") is not None:
        out["error_string"] = data["ErrorString"]
    if data.get("StartedOn") is not None:
        import capo_glue.types.timestamp

        out["started_on"] = capo_glue.types.timestamp._deserialize_aws_json_1_1(
            data["StartedOn"]
        )
    if data.get("LastModifiedOn") is not None:
        import capo_glue.types.timestamp

        out["last_modified_on"] = capo_glue.types.timestamp._deserialize_aws_json_1_1(
            data["LastModifiedOn"]
        )
    if data.get("CompletedOn") is not None:
        import capo_glue.types.timestamp

        out["completed_on"] = capo_glue.types.timestamp._deserialize_aws_json_1_1(
            data["CompletedOn"]
        )
    if data.get("ExecutionTime") is not None:
        out["execution_time"] = data["ExecutionTime"]
    else:
        out["execution_time"] = 0
    return out
