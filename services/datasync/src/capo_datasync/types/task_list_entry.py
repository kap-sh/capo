"""Generated from Smithy shape ``com.amazonaws.datasync#TaskListEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datasync.types.tag_value
    import capo_datasync.types.task_arn
    import capo_datasync.types.task_mode
    import capo_datasync.types.task_status


class TaskListEntry(TypedDict, closed=True):
    task_arn: NotRequired["capo_datasync.types.task_arn.TaskArn"]
    """<p>The Amazon Resource Name (ARN) of the task.</p>"""
    status: NotRequired["capo_datasync.types.task_status.TaskStatus"]
    """<p>The status of the task.</p>"""
    name: NotRequired["capo_datasync.types.tag_value.TagValue"]
    """<p>The name of the task.</p>"""
    task_mode: NotRequired["capo_datasync.types.task_mode.TaskMode"]
    """<p>The task mode that you're using. For more information, see <a href="https://docs.aws.amazon.com/datasync/latest/userguide/choosing-task-mode.html">Choosing a task mode for your data transfer</a>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TaskListEntry:
    out: TaskListEntry = {}  # type: ignore[typeddict-item]
    if data.get("TaskArn") is not None:
        out["task_arn"] = data["TaskArn"]
    if data.get("Status") is not None:
        import capo_datasync.types.task_status

        out["status"] = capo_datasync.types.task_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("TaskMode") is not None:
        import capo_datasync.types.task_mode

        out["task_mode"] = capo_datasync.types.task_mode._deserialize_aws_json_1_1(
            data["TaskMode"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> TaskListEntry:
    out: TaskListEntry = {}  # type: ignore[typeddict-item]
    if data.get("TaskArn") is not None:
        out["task_arn"] = data["TaskArn"]
    if data.get("Status") is not None:
        import capo_datasync.types.task_status

        out["status"] = capo_datasync.types.task_status._deserialize_cbor(
            data["Status"]
        )
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("TaskMode") is not None:
        import capo_datasync.types.task_mode

        out["task_mode"] = capo_datasync.types.task_mode._deserialize_cbor(
            data["TaskMode"]
        )
    return out
