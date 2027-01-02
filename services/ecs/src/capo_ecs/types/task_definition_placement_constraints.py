"""Generated from Smithy shape ``com.amazonaws.ecs#TaskDefinitionPlacementConstraints``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.task_definition_placement_constraint

TaskDefinitionPlacementConstraints: TypeAlias = list[
    "capo_ecs.types.task_definition_placement_constraint.TaskDefinitionPlacementConstraint"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TaskDefinitionPlacementConstraints) -> list:
    import capo_ecs.types.task_definition_placement_constraint

    out: list = []
    for item in value:
        out.append(
            capo_ecs.types.task_definition_placement_constraint._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> TaskDefinitionPlacementConstraints:
    import capo_ecs.types.task_definition_placement_constraint

    out: TaskDefinitionPlacementConstraints = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ecs.types.task_definition_placement_constraint._deserialize_aws_json_1_1(
                item
            )
        )
    return out
