"""Generated from Smithy shape ``com.amazonaws.ecs#TaskSets``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.task_set

TaskSets: TypeAlias = list["capo_ecs.types.task_set.TaskSet"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TaskSets:
    import capo_ecs.types.task_set

    out: TaskSets = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ecs.types.task_set._deserialize_aws_json_1_1(item))
    return out
