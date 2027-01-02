"""Generated from Smithy shape ``com.amazonaws.quicksight#SpaceResourceOperations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.space_resource_operation

SpaceResourceOperations: TypeAlias = list[
    "capo_quicksight.types.space_resource_operation.SpaceResourceOperation"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SpaceResourceOperations) -> list:
    import capo_quicksight.types.space_resource_operation

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.space_resource_operation._serialize_json(item))
    return out
