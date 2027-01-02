"""Generated from Smithy shape ``com.amazonaws.glue#TaskRunList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.task_run

TaskRunList: TypeAlias = list["capo_glue.types.task_run.TaskRun"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TaskRunList:
    import capo_glue.types.task_run

    out: TaskRunList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.task_run._deserialize_aws_json_1_1(item))
    return out
