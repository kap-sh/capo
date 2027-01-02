"""Generated from Smithy shape ``com.amazonaws.deadline#BatchGetStepIdentifiers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.batch_get_step_identifier

BatchGetStepIdentifiers: TypeAlias = list[
    "capo_deadline.types.batch_get_step_identifier.BatchGetStepIdentifier"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BatchGetStepIdentifiers) -> list:
    import capo_deadline.types.batch_get_step_identifier

    out: list = []
    for item in value:
        out.append(capo_deadline.types.batch_get_step_identifier._serialize_json(item))
    return out
