"""Generated from Smithy shape ``com.amazonaws.deadline#BatchGetJobEntityErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.get_job_entity_error

BatchGetJobEntityErrors: TypeAlias = list[
    "capo_deadline.types.get_job_entity_error.GetJobEntityError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetJobEntityErrors:
    import capo_deadline.types.get_job_entity_error

    out: BatchGetJobEntityErrors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.get_job_entity_error._deserialize_json(item))
    return out
