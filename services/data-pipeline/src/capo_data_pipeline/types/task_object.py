"""Generated from Smithy shape ``com.amazonaws.datapipeline#TaskObject``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_data_pipeline.types.id
    import capo_data_pipeline.types.pipeline_object_map
    import capo_data_pipeline.types.task_id


class TaskObject(TypedDict, closed=True):
    task_id: NotRequired["capo_data_pipeline.types.task_id.taskId"]
    """<p>An internal identifier for the task. This ID is passed to the <a>SetTaskStatus</a> and <a>ReportTaskProgress</a> actions.</p>"""
    pipeline_id: NotRequired["capo_data_pipeline.types.id.id"]
    """<p>The ID of the pipeline that provided the task.</p>"""
    attempt_id: NotRequired["capo_data_pipeline.types.id.id"]
    """<p>The ID of the pipeline task attempt object. AWS Data Pipeline uses this value to track how many times a task is attempted.</p>"""
    objects: NotRequired[
        "capo_data_pipeline.types.pipeline_object_map.PipelineObjectMap"
    ]
    """<p>Connection information for the location where the task runner will publish the output of the task.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TaskObject:
    out: TaskObject = {}  # type: ignore[typeddict-item]
    if data.get("taskId") is not None:
        out["task_id"] = data["taskId"]
    if data.get("pipelineId") is not None:
        out["pipeline_id"] = data["pipelineId"]
    if data.get("attemptId") is not None:
        out["attempt_id"] = data["attemptId"]
    if data.get("objects") is not None:
        import capo_data_pipeline.types.pipeline_object_map

        out["objects"] = (
            capo_data_pipeline.types.pipeline_object_map._deserialize_aws_json_1_1(
                data["objects"]
            )
        )
    return out
