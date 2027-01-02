"""Generated from Smithy shape ``com.amazonaws.resourcegroups#ListTagSyncTasksFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resource_groups.types.list_tag_sync_tasks_filter

ListTagSyncTasksFilterList: TypeAlias = list[
    "capo_resource_groups.types.list_tag_sync_tasks_filter.ListTagSyncTasksFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ListTagSyncTasksFilterList) -> list:
    import capo_resource_groups.types.list_tag_sync_tasks_filter

    out: list = []
    for item in value:
        out.append(
            capo_resource_groups.types.list_tag_sync_tasks_filter._serialize_json(item)
        )
    return out
