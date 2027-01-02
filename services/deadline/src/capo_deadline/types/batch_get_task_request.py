"""Generated from Smithy shape ``com.amazonaws.deadline#BatchGetTaskRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.batch_get_task_identifiers


class BatchGetTaskRequest(TypedDict, closed=True):
    identifiers: (
        "capo_deadline.types.batch_get_task_identifiers.BatchGetTaskIdentifiers"
    )
    """The list of task identifiers to retrieve. You can specify up to 100 identifiers per request."""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchGetTaskRequest) -> dict:
    out: dict = {}
    import capo_deadline.types.batch_get_task_identifiers

    out["identifiers"] = capo_deadline.types.batch_get_task_identifiers._serialize_json(
        value["identifiers"]
    )
    return out
