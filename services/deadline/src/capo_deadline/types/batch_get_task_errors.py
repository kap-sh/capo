"""Generated from Smithy shape ``com.amazonaws.deadline#BatchGetTaskErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.batch_get_task_error

BatchGetTaskErrors: TypeAlias = list[
    "capo_deadline.types.batch_get_task_error.BatchGetTaskError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetTaskErrors:
    import capo_deadline.types.batch_get_task_error

    out: BatchGetTaskErrors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.batch_get_task_error._deserialize_json(item))
    return out
