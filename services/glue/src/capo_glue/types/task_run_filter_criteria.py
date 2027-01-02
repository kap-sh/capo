"""Generated from Smithy shape ``com.amazonaws.glue#TaskRunFilterCriteria``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.task_status_type
    import capo_glue.types.task_type
    import capo_glue.types.timestamp


class TaskRunFilterCriteria(TypedDict, closed=True):
    task_run_type: NotRequired["capo_glue.types.task_type.TaskType"]
    """<p>The type of task run.</p>"""
    status: NotRequired["capo_glue.types.task_status_type.TaskStatusType"]
    """<p>The current status of the task run.</p>"""
    started_before: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>Filter on task runs started before this date.</p>"""
    started_after: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>Filter on task runs started after this date.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TaskRunFilterCriteria) -> dict:
    out: dict = {}
    if "task_run_type" in value:
        import capo_glue.types.task_type

        out["TaskRunType"] = capo_glue.types.task_type._serialize_aws_json_1_1(
            value["task_run_type"]
        )
    if "status" in value:
        import capo_glue.types.task_status_type

        out["Status"] = capo_glue.types.task_status_type._serialize_aws_json_1_1(
            value["status"]
        )
    if "started_before" in value:
        import capo_glue.types.timestamp

        out["StartedBefore"] = capo_glue.types.timestamp._serialize_aws_json_1_1(
            value["started_before"]
        )
    if "started_after" in value:
        import capo_glue.types.timestamp

        out["StartedAfter"] = capo_glue.types.timestamp._serialize_aws_json_1_1(
            value["started_after"]
        )
    return out
