"""Generated from Smithy shape ``com.amazonaws.deadline#BatchGetTaskIdentifiers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.batch_get_task_identifier

BatchGetTaskIdentifiers: TypeAlias = list[
    "capo_deadline.types.batch_get_task_identifier.BatchGetTaskIdentifier"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BatchGetTaskIdentifiers) -> list:
    import capo_deadline.types.batch_get_task_identifier

    out: list = []
    for item in value:
        out.append(capo_deadline.types.batch_get_task_identifier._serialize_json(item))
    return out
