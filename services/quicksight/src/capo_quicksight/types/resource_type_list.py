"""Generated from Smithy shape ``com.amazonaws.quicksight#ResourceTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.resource_type

ResourceTypeList: TypeAlias = list["capo_quicksight.types.resource_type.ResourceType"]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceTypeList) -> list:
    import capo_quicksight.types.resource_type

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.resource_type._serialize_json(item))
    return out
