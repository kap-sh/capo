"""Generated from Smithy shape ``com.amazonaws.resourcegroups#TagSyncTaskList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resource_groups.types.tag_sync_task_item

TagSyncTaskList: TypeAlias = list[
    "capo_resource_groups.types.tag_sync_task_item.TagSyncTaskItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TagSyncTaskList:
    import capo_resource_groups.types.tag_sync_task_item

    out: TagSyncTaskList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_resource_groups.types.tag_sync_task_item._deserialize_json(item)
        )
    return out
