"""Generated from Smithy shape ``com.amazonaws.omics#TaskList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.task_list_item

TaskList: TypeAlias = list["capo_omics.types.task_list_item.TaskListItem"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TaskList:
    import capo_omics.types.task_list_item

    out: TaskList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_omics.types.task_list_item._deserialize_json(item))
    return out
