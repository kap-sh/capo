"""Generated from Smithy shape ``com.amazonaws.deadline#BatchUpdateTaskItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.batch_update_task_item

BatchUpdateTaskItems: TypeAlias = list[
    "capo_deadline.types.batch_update_task_item.BatchUpdateTaskItem"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BatchUpdateTaskItems) -> list:
    import capo_deadline.types.batch_update_task_item

    out: list = []
    for item in value:
        out.append(capo_deadline.types.batch_update_task_item._serialize_json(item))
    return out
