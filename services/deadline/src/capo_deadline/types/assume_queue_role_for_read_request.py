"""Generated from Smithy shape ``com.amazonaws.deadline#AssumeQueueRoleForReadRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.farm_id
    import capo_deadline.types.queue_id


class AssumeQueueRoleForReadRequest(TypedDict, closed=True):
    farm_id: "capo_deadline.types.farm_id.FarmId"
    """The farm ID of the farm containing the queue."""
    queue_id: "capo_deadline.types.queue_id.QueueId"
    """The queue ID."""


# --- restJson1 ser/de ---
def _serialize_json(value: AssumeQueueRoleForReadRequest) -> dict:
    out: dict = {}
    return out
