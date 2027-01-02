"""Generated from Smithy shape ``com.amazonaws.outposts#CapacityTaskList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_outposts.types.capacity_task_summary

CapacityTaskList: TypeAlias = list[
    "capo_outposts.types.capacity_task_summary.CapacityTaskSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CapacityTaskList:
    import capo_outposts.types.capacity_task_summary

    out: CapacityTaskList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_outposts.types.capacity_task_summary._deserialize_json(item))
    return out
