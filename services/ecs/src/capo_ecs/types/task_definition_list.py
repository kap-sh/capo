"""Generated from Smithy shape ``com.amazonaws.ecs#TaskDefinitionList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.task_definition

TaskDefinitionList: TypeAlias = list["capo_ecs.types.task_definition.TaskDefinition"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TaskDefinitionList:
    import capo_ecs.types.task_definition

    out: TaskDefinitionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ecs.types.task_definition._deserialize_aws_json_1_1(item))
    return out


def _redact_sensitive(value: TaskDefinitionList) -> list[Any]:
    import capo_ecs.types.task_definition

    return [capo_ecs.types.task_definition._redact_sensitive(item) for item in value]
