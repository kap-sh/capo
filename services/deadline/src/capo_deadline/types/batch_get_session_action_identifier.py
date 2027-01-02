"""Generated from Smithy shape ``com.amazonaws.deadline#BatchGetSessionActionIdentifier``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.farm_id
    import capo_deadline.types.job_id
    import capo_deadline.types.queue_id
    import capo_deadline.types.session_action_id


class BatchGetSessionActionIdentifier(TypedDict, closed=True):
    farm_id: "capo_deadline.types.farm_id.FarmId"
    """The farm ID of the session action."""
    queue_id: "capo_deadline.types.queue_id.QueueId"
    """The queue ID of the session action."""
    job_id: "capo_deadline.types.job_id.JobId"
    """The job ID of the session action."""
    session_action_id: "capo_deadline.types.session_action_id.SessionActionId"
    """The session action ID."""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchGetSessionActionIdentifier) -> dict:
    out: dict = {}
    out["farmId"] = value["farm_id"]
    out["queueId"] = value["queue_id"]
    out["jobId"] = value["job_id"]
    out["sessionActionId"] = value["session_action_id"]
    return out
