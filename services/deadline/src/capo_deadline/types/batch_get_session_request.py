"""Generated from Smithy shape ``com.amazonaws.deadline#BatchGetSessionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.batch_get_session_identifiers


class BatchGetSessionRequest(TypedDict, closed=True):
    identifiers: (
        "capo_deadline.types.batch_get_session_identifiers.BatchGetSessionIdentifiers"
    )
    """The list of session identifiers to retrieve. You can specify up to 100 identifiers per request."""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchGetSessionRequest) -> dict:
    out: dict = {}
    import capo_deadline.types.batch_get_session_identifiers

    out["identifiers"] = (
        capo_deadline.types.batch_get_session_identifiers._serialize_json(
            value["identifiers"]
        )
    )
    return out
