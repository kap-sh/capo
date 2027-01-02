"""Generated from Smithy shape ``com.amazonaws.deadline#BatchGetJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.batch_get_job_identifiers


class BatchGetJobRequest(TypedDict, closed=True):
    identifiers: "capo_deadline.types.batch_get_job_identifiers.BatchGetJobIdentifiers"
    """The list of job identifiers to retrieve. You can specify up to 100 identifiers per request."""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchGetJobRequest) -> dict:
    out: dict = {}
    import capo_deadline.types.batch_get_job_identifiers

    out["identifiers"] = capo_deadline.types.batch_get_job_identifiers._serialize_json(
        value["identifiers"]
    )
    return out
