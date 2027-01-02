"""Generated from Smithy shape ``com.amazonaws.resourceexplorer2#ResourcePropertyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resource_explorer_2.types.resource_property

ResourcePropertyList: TypeAlias = list[
    "capo_resource_explorer_2.types.resource_property.ResourceProperty"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ResourcePropertyList:
    import capo_resource_explorer_2.types.resource_property

    out: ResourcePropertyList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_resource_explorer_2.types.resource_property._deserialize_json(item)
        )
    return out
