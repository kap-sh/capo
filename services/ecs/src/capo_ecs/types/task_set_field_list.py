"""Generated from Smithy shape ``com.amazonaws.ecs#TaskSetFieldList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.task_set_field

TaskSetFieldList: TypeAlias = list["capo_ecs.types.task_set_field.TaskSetField"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TaskSetFieldList) -> list:
    import capo_ecs.types.task_set_field

    out: list = []
    for item in value:
        out.append(capo_ecs.types.task_set_field._serialize_aws_json_1_1(item))
    return out
