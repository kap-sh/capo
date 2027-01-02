"""Generated from Smithy shape ``com.amazonaws.deadline#BatchUpdateJobRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.batch_update_job_items
    import capo_deadline.types.client_token


class BatchUpdateJobRequest(TypedDict, closed=True):
    client_token: NotRequired["capo_deadline.types.client_token.ClientToken"]
    """The unique token which the server uses to recognize retries of the same request."""
    jobs: "capo_deadline.types.batch_update_job_items.BatchUpdateJobItems"
    """The list of jobs to update. You can specify up to 100 jobs per request."""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchUpdateJobRequest) -> dict:
    out: dict = {}
    import capo_deadline.types.batch_update_job_items

    out["jobs"] = capo_deadline.types.batch_update_job_items._serialize_json(
        value["jobs"]
    )
    return out


def _redact_sensitive(value: BatchUpdateJobRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "jobs" in value:
        import capo_deadline.types.batch_update_job_items

        out["jobs"] = capo_deadline.types.batch_update_job_items._redact_sensitive(
            value["jobs"]
        )
    return out
