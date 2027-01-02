"""Generated from Smithy shape ``com.amazonaws.batch#ResourceRequirements``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.resource_requirement

ResourceRequirements: TypeAlias = list[
    "capo_batch.types.resource_requirement.ResourceRequirement"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceRequirements) -> list:
    import capo_batch.types.resource_requirement

    out: list = []
    for item in value:
        out.append(capo_batch.types.resource_requirement._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ResourceRequirements:
    import capo_batch.types.resource_requirement

    out: ResourceRequirements = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.resource_requirement._deserialize_json(item))
    return out
