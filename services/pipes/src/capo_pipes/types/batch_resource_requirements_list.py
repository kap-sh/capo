"""Generated from Smithy shape ``com.amazonaws.pipes#BatchResourceRequirementsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pipes.types.batch_resource_requirement

BatchResourceRequirementsList: TypeAlias = list[
    "capo_pipes.types.batch_resource_requirement.BatchResourceRequirement"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BatchResourceRequirementsList) -> list:
    import capo_pipes.types.batch_resource_requirement

    out: list = []
    for item in value:
        out.append(capo_pipes.types.batch_resource_requirement._serialize_json(item))
    return out


def _deserialize_json(data: list) -> BatchResourceRequirementsList:
    import capo_pipes.types.batch_resource_requirement

    out: BatchResourceRequirementsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pipes.types.batch_resource_requirement._deserialize_json(item))
    return out
