"""Generated from Smithy shape ``com.amazonaws.resourcegroups#GroupFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resource_groups.types.group_filter

GroupFilterList: TypeAlias = list["capo_resource_groups.types.group_filter.GroupFilter"]


# --- restJson1 ser/de ---
def _serialize_json(value: GroupFilterList) -> list:
    import capo_resource_groups.types.group_filter

    out: list = []
    for item in value:
        out.append(capo_resource_groups.types.group_filter._serialize_json(item))
    return out
