"""Generated from Smithy shape ``com.amazonaws.resourcegroups#ListGroupResourcesItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resource_groups.types.list_group_resources_item

ListGroupResourcesItemList: TypeAlias = list[
    "capo_resource_groups.types.list_group_resources_item.ListGroupResourcesItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListGroupResourcesItemList:
    import capo_resource_groups.types.list_group_resources_item

    out: ListGroupResourcesItemList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_resource_groups.types.list_group_resources_item._deserialize_json(item)
        )
    return out
