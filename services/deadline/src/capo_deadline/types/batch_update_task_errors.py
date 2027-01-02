"""Generated from Smithy shape ``com.amazonaws.deadline#BatchUpdateTaskErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.batch_update_task_error

BatchUpdateTaskErrors: TypeAlias = list[
    "capo_deadline.types.batch_update_task_error.BatchUpdateTaskError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchUpdateTaskErrors:
    import capo_deadline.types.batch_update_task_error

    out: BatchUpdateTaskErrors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.batch_update_task_error._deserialize_json(item))
    return out
