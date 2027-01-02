"""Generated from Smithy shape ``com.amazonaws.pipes#EcsResourceRequirementsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pipes.types.ecs_resource_requirement

EcsResourceRequirementsList: TypeAlias = list[
    "capo_pipes.types.ecs_resource_requirement.EcsResourceRequirement"
]


# --- restJson1 ser/de ---
def _serialize_json(value: EcsResourceRequirementsList) -> list:
    import capo_pipes.types.ecs_resource_requirement

    out: list = []
    for item in value:
        out.append(capo_pipes.types.ecs_resource_requirement._serialize_json(item))
    return out


def _deserialize_json(data: list) -> EcsResourceRequirementsList:
    import capo_pipes.types.ecs_resource_requirement

    out: EcsResourceRequirementsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pipes.types.ecs_resource_requirement._deserialize_json(item))
    return out
