"""Generated from Smithy shape ``com.amazonaws.deadline#BatchGetWorkerIdentifiers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.batch_get_worker_identifier

BatchGetWorkerIdentifiers: TypeAlias = list[
    "capo_deadline.types.batch_get_worker_identifier.BatchGetWorkerIdentifier"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BatchGetWorkerIdentifiers) -> list:
    import capo_deadline.types.batch_get_worker_identifier

    out: list = []
    for item in value:
        out.append(
            capo_deadline.types.batch_get_worker_identifier._serialize_json(item)
        )
    return out
