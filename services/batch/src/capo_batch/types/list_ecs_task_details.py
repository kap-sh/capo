"""Generated from Smithy shape ``com.amazonaws.batch#ListEcsTaskDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.ecs_task_details

ListEcsTaskDetails: TypeAlias = list["capo_batch.types.ecs_task_details.EcsTaskDetails"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListEcsTaskDetails:
    import capo_batch.types.ecs_task_details

    out: ListEcsTaskDetails = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.ecs_task_details._deserialize_json(item))
    return out
