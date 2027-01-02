"""Generated from Smithy shape ``com.amazonaws.deadline#BatchUpdateJobErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.batch_update_job_error

BatchUpdateJobErrors: TypeAlias = list[
    "capo_deadline.types.batch_update_job_error.BatchUpdateJobError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchUpdateJobErrors:
    import capo_deadline.types.batch_update_job_error

    out: BatchUpdateJobErrors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.batch_update_job_error._deserialize_json(item))
    return out
