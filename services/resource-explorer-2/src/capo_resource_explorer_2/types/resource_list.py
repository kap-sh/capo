"""Generated from Smithy shape ``com.amazonaws.resourceexplorer2#ResourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resource_explorer_2.types.resource

ResourceList: TypeAlias = list["capo_resource_explorer_2.types.resource.Resource"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ResourceList:
    import capo_resource_explorer_2.types.resource

    out: ResourceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_resource_explorer_2.types.resource._deserialize_json(item))
    return out
