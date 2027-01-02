"""Generated from Smithy shape ``com.amazonaws.deadline#BatchGetSessionIdentifier``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.farm_id
    import capo_deadline.types.job_id
    import capo_deadline.types.queue_id
    import capo_deadline.types.session_id


class BatchGetSessionIdentifier(TypedDict, closed=True):
    farm_id: "capo_deadline.types.farm_id.FarmId"
    """The farm ID of the session."""
    queue_id: "capo_deadline.types.queue_id.QueueId"
    """The queue ID of the session."""
    job_id: "capo_deadline.types.job_id.JobId"
    """The job ID of the session."""
    session_id: "capo_deadline.types.session_id.SessionId"
    """The session ID."""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchGetSessionIdentifier) -> dict:
    out: dict = {}
    out["farmId"] = value["farm_id"]
    out["queueId"] = value["queue_id"]
    out["jobId"] = value["job_id"]
    out["sessionId"] = value["session_id"]
    return out
