"""Generated from Smithy shape ``com.amazonaws.deadline#BatchGetJobErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.batch_get_job_error

BatchGetJobErrors: TypeAlias = list[
    "capo_deadline.types.batch_get_job_error.BatchGetJobError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetJobErrors:
    import capo_deadline.types.batch_get_job_error

    out: BatchGetJobErrors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.batch_get_job_error._deserialize_json(item))
    return out
