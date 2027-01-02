"""Generated from Smithy shape ``com.amazonaws.outposts#CapacityTaskStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_outposts.types.capacity_task_status

CapacityTaskStatusList: TypeAlias = list[
    "capo_outposts.types.capacity_task_status.CapacityTaskStatus"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CapacityTaskStatusList) -> list:
    import capo_outposts.types.capacity_task_status

    out: list = []
    for item in value:
        out.append(capo_outposts.types.capacity_task_status._serialize_json(item))
    return out
