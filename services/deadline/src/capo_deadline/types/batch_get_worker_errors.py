"""Generated from Smithy shape ``com.amazonaws.deadline#BatchGetWorkerErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.batch_get_worker_error

BatchGetWorkerErrors: TypeAlias = list[
    "capo_deadline.types.batch_get_worker_error.BatchGetWorkerError"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> BatchGetWorkerErrors:
    import capo_deadline.types.batch_get_worker_error

    out: BatchGetWorkerErrors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.batch_get_worker_error.deserialize_json(item))
    return out
