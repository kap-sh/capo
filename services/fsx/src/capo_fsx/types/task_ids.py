"""Generated from Smithy shape ``com.amazonaws.fsx#TaskIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.task_id

TaskIds: TypeAlias = list["capo_fsx.types.task_id.TaskId"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TaskIds) -> list:
    return list(value)
