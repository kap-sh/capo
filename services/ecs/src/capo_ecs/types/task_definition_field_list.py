"""Generated from Smithy shape ``com.amazonaws.ecs#TaskDefinitionFieldList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.task_definition_field

TaskDefinitionFieldList: TypeAlias = list[
    "capo_ecs.types.task_definition_field.TaskDefinitionField"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TaskDefinitionFieldList) -> list:
    import capo_ecs.types.task_definition_field

    out: list = []
    for item in value:
        out.append(capo_ecs.types.task_definition_field._serialize_aws_json_1_1(item))
    return out
