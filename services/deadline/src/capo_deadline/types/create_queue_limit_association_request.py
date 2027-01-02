"""Generated from Smithy shape ``com.amazonaws.deadline#CreateQueueLimitAssociationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.farm_id
    import capo_deadline.types.limit_id
    import capo_deadline.types.queue_id


class CreateQueueLimitAssociationRequest(TypedDict, closed=True):
    farm_id: "capo_deadline.types.farm_id.FarmId"
    """The unique identifier of the farm that contains the queue and limit to associate."""
    queue_id: "capo_deadline.types.queue_id.QueueId"
    """The unique identifier of the queue to associate with the limit."""
    limit_id: "capo_deadline.types.limit_id.LimitId"
    """The unique identifier of the limit to associate with the queue."""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateQueueLimitAssociationRequest) -> dict:
    out: dict = {}
    out["queueId"] = value["queue_id"]
    out["limitId"] = value["limit_id"]
    return out
