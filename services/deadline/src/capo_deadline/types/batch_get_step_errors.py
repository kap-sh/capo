"""Generated from Smithy shape ``com.amazonaws.deadline#BatchGetStepErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.batch_get_step_error

BatchGetStepErrors: TypeAlias = list[
    "capo_deadline.types.batch_get_step_error.BatchGetStepError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetStepErrors:
    import capo_deadline.types.batch_get_step_error

    out: BatchGetStepErrors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.batch_get_step_error._deserialize_json(item))
    return out
