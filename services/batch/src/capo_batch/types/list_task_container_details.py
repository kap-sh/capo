"""Generated from Smithy shape ``com.amazonaws.batch#ListTaskContainerDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.task_container_details

ListTaskContainerDetails: TypeAlias = list[
    "capo_batch.types.task_container_details.TaskContainerDetails"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListTaskContainerDetails:
    import capo_batch.types.task_container_details

    out: ListTaskContainerDetails = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.task_container_details._deserialize_json(item))
    return out
