"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEcsTaskDefinitionContainerDefinitionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_ecs_task_definition_container_definitions_details

AwsEcsTaskDefinitionContainerDefinitionsList: TypeAlias = list[
    "capo_securityhub.types.aws_ecs_task_definition_container_definitions_details.AwsEcsTaskDefinitionContainerDefinitionsDetails"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsEcsTaskDefinitionContainerDefinitionsList) -> list:
    import capo_securityhub.types.aws_ecs_task_definition_container_definitions_details

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_ecs_task_definition_container_definitions_details._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AwsEcsTaskDefinitionContainerDefinitionsList:
    import capo_securityhub.types.aws_ecs_task_definition_container_definitions_details

    out: AwsEcsTaskDefinitionContainerDefinitionsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_ecs_task_definition_container_definitions_details._deserialize_json(
                item
            )
        )
    return out
