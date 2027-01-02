"""Generated from Smithy shape ``com.amazonaws.resourcegroups#ResourceFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resource_groups.types.resource_filter

ResourceFilterList: TypeAlias = list[
    "capo_resource_groups.types.resource_filter.ResourceFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceFilterList) -> list:
    import capo_resource_groups.types.resource_filter

    out: list = []
    for item in value:
        out.append(capo_resource_groups.types.resource_filter._serialize_json(item))
    return out
