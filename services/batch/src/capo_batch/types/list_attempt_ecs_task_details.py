"""Generated from Smithy shape ``com.amazonaws.batch#ListAttemptEcsTaskDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.attempt_ecs_task_details

ListAttemptEcsTaskDetails: TypeAlias = list[
    "capo_batch.types.attempt_ecs_task_details.AttemptEcsTaskDetails"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ListAttemptEcsTaskDetails:
    import capo_batch.types.attempt_ecs_task_details

    out: ListAttemptEcsTaskDetails = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.attempt_ecs_task_details.deserialize_json(item))
    return out
