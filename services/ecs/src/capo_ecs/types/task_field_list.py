"""Generated from Smithy shape ``com.amazonaws.ecs#TaskFieldList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.task_field

TaskFieldList: TypeAlias = list["capo_ecs.types.task_field.TaskField"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TaskFieldList) -> list:
    import capo_ecs.types.task_field

    out: list = []
    for item in value:
        out.append(capo_ecs.types.task_field._serialize_aws_json_1_1(item))
    return out
