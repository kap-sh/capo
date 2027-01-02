"""Generated from Smithy shape ``com.amazonaws.deadline#BatchGetJobIdentifiers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.batch_get_job_identifier

BatchGetJobIdentifiers: TypeAlias = list[
    "capo_deadline.types.batch_get_job_identifier.BatchGetJobIdentifier"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BatchGetJobIdentifiers) -> list:
    import capo_deadline.types.batch_get_job_identifier

    out: list = []
    for item in value:
        out.append(capo_deadline.types.batch_get_job_identifier._serialize_json(item))
    return out
