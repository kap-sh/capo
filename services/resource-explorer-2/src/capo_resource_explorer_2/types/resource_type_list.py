"""Generated from Smithy shape ``com.amazonaws.resourceexplorer2#ResourceTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resource_explorer_2.types.supported_resource_type

ResourceTypeList: TypeAlias = list[
    "capo_resource_explorer_2.types.supported_resource_type.SupportedResourceType"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ResourceTypeList:
    import capo_resource_explorer_2.types.supported_resource_type

    out: ResourceTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_resource_explorer_2.types.supported_resource_type._deserialize_json(
                item
            )
        )
    return out
