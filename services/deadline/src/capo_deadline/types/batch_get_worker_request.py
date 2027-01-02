"""Generated from Smithy shape ``com.amazonaws.deadline#BatchGetWorkerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.batch_get_worker_identifiers


class BatchGetWorkerRequest(TypedDict, closed=True):
    identifiers: (
        "capo_deadline.types.batch_get_worker_identifiers.BatchGetWorkerIdentifiers"
    )
    """The list of worker identifiers to retrieve. You can specify up to 100 identifiers per request."""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchGetWorkerRequest) -> dict:
    out: dict = {}
    import capo_deadline.types.batch_get_worker_identifiers

    out["identifiers"] = (
        capo_deadline.types.batch_get_worker_identifiers._serialize_json(
            value["identifiers"]
        )
    )
    return out
